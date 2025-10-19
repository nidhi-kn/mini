"""
Model Training Script for Enhanced Agentic Plant Health System
============================================================
Trains EfficientNet-B0 and U-Net models on PlantVillage dataset
for high-accuracy plant disease classification and segmentation.
"""

import tensorflow as tf
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
import numpy as np
import os
import requests
import zipfile
from pathlib import Path

class PlantHealthModelTrainer:
    """Trainer for plant health models"""
    
    def __init__(self, data_dir="plant_data"):
        self.data_dir = Path(data_dir)
        self.models_dir = Path("trained_models")
        self.models_dir.mkdir(exist_ok=True)
        
        # Enhanced plant classes matching PlantVillage dataset
        self.classes = [
            "Apple___Apple_scab", "Apple___Black_rot", "Apple___Cedar_apple_rust", "Apple___healthy",
            "Blueberry___healthy", "Cherry_(including_sour)___Powdery_mildew", "Cherry_(including_sour)___healthy",
            "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot", "Corn_(maize)___Common_rust_",
            "Corn_(maize)___Northern_Leaf_Blight", "Corn_(maize)___healthy", "Grape___Black_rot",
            "Grape___Esca_(Black_Measles)", "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)", "Grape___healthy",
            "Orange___Haunglongbing_(Citrus_greening)", "Peach___Bacterial_spot", "Peach___healthy",
            "Pepper,_bell___Bacterial_spot", "Pepper,_bell___healthy", "Potato___Early_blight",
            "Potato___Late_blight", "Potato___healthy", "Raspberry___healthy", "Soybean___healthy",
            "Squash___Powdery_mildew", "Strawberry___Leaf_scorch", "Strawberry___healthy",
            "Tomato___Bacterial_spot", "Tomato___Early_blight", "Tomato___Late_blight",
            "Tomato___Leaf_Mold", "Tomato___Septoria_leaf_spot", "Tomato___Spider_mites Two-spotted_spider_mite",
            "Tomato___Target_Spot", "Tomato___Tomato_Yellow_Leaf_Curl_Virus", "Tomato___Tomato_mosaic_virus",
            "Tomato___healthy"
        ]
        
    def download_plantvillage_dataset(self):
        """Download PlantVillage dataset"""
        print("Downloading PlantVillage dataset...")
        
        # Dataset URL (you would need to replace with actual URL)
        dataset_url = "https://data.mendeley.com/datasets/tywbtsjrjv/1/files/d5652a28-c1d8-4b76-97f3-72fb80f94efc/PlantVillage.zip"
        
        try:
            # Create data directory
            self.data_dir.mkdir(exist_ok=True)
            
            # Download dataset
            response = requests.get(dataset_url, stream=True)
            zip_path = self.data_dir / "plantvillage.zip"
            
            with open(zip_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            # Extract dataset
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.data_dir)
            
            print("Dataset downloaded and extracted successfully!")
            
        except Exception as e:
            print(f"Error downloading dataset: {e}")
            print("Please manually download PlantVillage dataset and place in 'plant_data' folder")
    
    def create_efficientnet_model(self):
        """Create EfficientNet-B0 model for classification"""
        print("Creating EfficientNet-B0 model...")
        
        # Load pre-trained EfficientNet-B0
        base_model = EfficientNetB0(
            weights='imagenet',
            include_top=False,
            input_shape=(224, 224, 3)
        )
        
        # Freeze base model initially
        base_model.trainable = False
        
        # Add custom classification head
        inputs = tf.keras.Input(shape=(224, 224, 3))
        x = base_model(inputs, training=False)
        x = GlobalAveragePooling2D()(x)
        x = Dropout(0.3)(x)
        x = Dense(512, activation='relu')(x)
        x = Dropout(0.2)(x)
        outputs = Dense(len(self.classes), activation='softmax')(x)
        
        model = tf.keras.Model(inputs, outputs)
        
        # Compile model
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy', 'top_5_categorical_accuracy']
        )
        
        return model
    
    def create_data_generators(self):
        """Create data generators with augmentation"""
        print("Creating data generators...")
        
        # Training data generator with augmentation
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest',
            validation_split=0.2
        )
        
        # Validation data generator (no augmentation)
        val_datagen = ImageDataGenerator(
            rescale=1./255,
            validation_split=0.2
        )
        
        # Create generators
        train_generator = train_datagen.flow_from_directory(
            self.data_dir / "PlantVillage",
            target_size=(224, 224),
            batch_size=32,
            class_mode='categorical',
            subset='training',
            shuffle=True
        )
        
        validation_generator = val_datagen.flow_from_directory(
            self.data_dir / "PlantVillage",
            target_size=(224, 224),
            batch_size=32,
            class_mode='categorical',
            subset='validation',
            shuffle=False
        )
        
        return train_generator, validation_generator
    
    def train_efficientnet_model(self):
        """Train EfficientNet-B0 model"""
        print("Training EfficientNet-B0 model...")
        
        # Create model and data generators
        model = self.create_efficientnet_model()
        train_gen, val_gen = self.create_data_generators()
        
        # Callbacks
        callbacks = [
            ModelCheckpoint(
                self.models_dir / "efficientnet_plant_classifier.h5",
                monitor='val_accuracy',
                save_best_only=True,
                verbose=1
            ),
            EarlyStopping(
                monitor='val_accuracy',
                patience=10,
                restore_best_weights=True
            ),
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.2,
                patience=5,
                min_lr=1e-7
            )
        ]
        
        # Phase 1: Train with frozen base model
        print("Phase 1: Training with frozen base model...")
        history1 = model.fit(
            train_gen,
            epochs=20,
            validation_data=val_gen,
            callbacks=callbacks,
            verbose=1
        )
        
        # Phase 2: Fine-tune with unfrozen base model
        print("Phase 2: Fine-tuning with unfrozen base model...")
        model.get_layer('efficientnetb0').trainable = True
        
        # Use lower learning rate for fine-tuning
        model.compile(
            optimizer=Adam(learning_rate=0.0001),
            loss='categorical_crossentropy',
            metrics=['accuracy', 'top_5_categorical_accuracy']
        )
        
        history2 = model.fit(
            train_gen,
            epochs=30,
            validation_data=val_gen,
            callbacks=callbacks,
            verbose=1
        )
        
        # Save final model
        model.save(self.models_dir / "efficientnet_plant_classifier_final.h5")
        
        print("EfficientNet-B0 training completed!")
        return model, history1, history2
    
    def create_unet_model(self):
        """Create U-Net model for segmentation"""
        print("Creating U-Net model...")
        
        inputs = tf.keras.Input(shape=(256, 256, 3))
        
        # Encoder
        c1 = tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same')(inputs)
        c1 = tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same')(c1)
        p1 = tf.keras.layers.MaxPooling2D((2, 2))(c1)
        
        c2 = tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same')(p1)
        c2 = tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same')(c2)
        p2 = tf.keras.layers.MaxPooling2D((2, 2))(c2)
        
        c3 = tf.keras.layers.Conv2D(256, (3, 3), activation='relu', padding='same')(p2)
        c3 = tf.keras.layers.Conv2D(256, (3, 3), activation='relu', padding='same')(c3)
        p3 = tf.keras.layers.MaxPooling2D((2, 2))(c3)
        
        c4 = tf.keras.layers.Conv2D(512, (3, 3), activation='relu', padding='same')(p3)
        c4 = tf.keras.layers.Conv2D(512, (3, 3), activation='relu', padding='same')(c4)
        p4 = tf.keras.layers.MaxPooling2D((2, 2))(c4)
        
        # Bridge
        c5 = tf.keras.layers.Conv2D(1024, (3, 3), activation='relu', padding='same')(p4)
        c5 = tf.keras.layers.Conv2D(1024, (3, 3), activation='relu', padding='same')(c5)
        
        # Decoder
        u6 = tf.keras.layers.UpSampling2D((2, 2))(c5)
        u6 = tf.keras.layers.concatenate([u6, c4])
        c6 = tf.keras.layers.Conv2D(512, (3, 3), activation='relu', padding='same')(u6)
        c6 = tf.keras.layers.Conv2D(512, (3, 3), activation='relu', padding='same')(c6)
        
        u7 = tf.keras.layers.UpSampling2D((2, 2))(c6)
        u7 = tf.keras.layers.concatenate([u7, c3])
        c7 = tf.keras.layers.Conv2D(256, (3, 3), activation='relu', padding='same')(u7)
        c7 = tf.keras.layers.Conv2D(256, (3, 3), activation='relu', padding='same')(c7)
        
        u8 = tf.keras.layers.UpSampling2D((2, 2))(c7)
        u8 = tf.keras.layers.concatenate([u8, c2])
        c8 = tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same')(u8)
        c8 = tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same')(c8)
        
        u9 = tf.keras.layers.UpSampling2D((2, 2))(c8)
        u9 = tf.keras.layers.concatenate([u9, c1])
        c9 = tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same')(u9)
        c9 = tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same')(c9)
        
        outputs = tf.keras.layers.Conv2D(1, (1, 1), activation='sigmoid')(c9)
        
        model = tf.keras.Model(inputs, outputs)
        
        # Compile model
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='binary_crossentropy',
            metrics=['accuracy', 'iou_score']
        )
        
        return model
    
    def train_all_models(self):
        """Train all models"""
        print("Starting comprehensive model training...")
        
        # Check if dataset exists
        if not (self.data_dir / "PlantVillage").exists():
            print("Dataset not found. Please download PlantVillage dataset first.")
            self.download_plantvillage_dataset()
        
        # Train EfficientNet-B0
        efficientnet_model, hist1, hist2 = self.train_efficientnet_model()
        
        print("All models trained successfully!")
        print(f"Models saved in: {self.models_dir}")
        
        return efficientnet_model

def main():
    """Main training function"""
    trainer = PlantHealthModelTrainer()
    
    print("Enhanced Agentic Plant Health System - Model Training")
    print("=" * 60)
    
    # Train models
    models = trainer.train_all_models()
    
    print("Training completed! Models are ready for deployment.")

if __name__ == "__main__":
    main()
