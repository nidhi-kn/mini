"""
Observer Agent - Autonomous Image Preprocessing
Capabilities:
- Autonomous image quality assessment
- Adaptive preprocessing based on image characteristics
- Decision-making for preprocessing strategy
- Event publishing for downstream agents
"""

import numpy as np
import cv2
from typing import Dict, Any
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.base_agent import BaseAgent


class ObserverAgent(BaseAgent):
    """
    Autonomous agent for image observation and preprocessing.
    Makes decisions about preprocessing strategy based on image analysis.
    """
    
    def __init__(self):
        super().__init__(
            name="ObserverAgent",
            capabilities=["image_preprocessing", "leaf_isolation", "quality_assessment"]
        )
        self.preprocessing_strategies = ["adaptive", "standard", "enhanced"]
    
    def _setup_subscriptions(self):
        """Subscribe to relevant events"""
        # Could subscribe to image_received events
        self.message_bus.subscribe("request_reprocess", self._handle_reprocess_request)
    
    async def _handle_reprocess_request(self, message):
        """Handle request to reprocess image"""
        self.log(f"Received reprocess request from {message.sender}", "INFO")
        # Agent could decide to reprocess with different strategy
    
    def decide_action(self, context: Dict[str, Any]) -> str:
        """
        Autonomous decision-making for preprocessing strategy.
        Agent analyzes image and decides best approach.
        """
        image = context.get("image")
        
        if image is None:
            return "request_image"
        
        # Assess image quality
        quality_score = self._assess_image_quality(image)
        
        # Agent makes autonomous decision - be more forgiving
        # Only reject extremely poor quality images (almost never)
        if quality_score < 0.05:
            self.log("Extremely low quality. Requesting better image.", "WARN")
            return "request_better_image"
        elif quality_score < 0.5:
            self.log("Medium quality. Using enhanced preprocessing.", "INFO")
            return "enhanced_preprocessing"
        else:
            self.log("Good quality. Using standard preprocessing.", "INFO")
            return "standard_preprocessing"
    
    def _assess_image_quality(self, image: np.ndarray) -> float:
        """
        Assess image quality autonomously.
        Returns score 0-1.
        More lenient to accept various image qualities.
        """
        # Check resolution
        h, w = image.shape[:2]
        if h < 50 or w < 50:
            return 0.1  # Only reject truly tiny images
        
        # Resolution score (more lenient)
        resolution_score = min(1.0, (h * w) / (200 * 200))
        
        # Check brightness
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        brightness = np.mean(gray) / 255.0
        
        # More lenient brightness scoring
        if 0.2 < brightness < 0.9:
            brightness_score = 1.0
        elif 0.1 < brightness < 0.95:
            brightness_score = 0.7
        else:
            brightness_score = 0.5
        
        # Check contrast
        contrast = np.std(gray) / 128.0
        contrast_score = min(1.0, contrast * 1.5)  # Boost contrast score
        
        # Check sharpness (Laplacian variance)
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        sharpness = np.var(laplacian) / 1000.0
        sharpness_score = min(1.0, sharpness * 2.0)  # Boost sharpness score
        
        # Combine metrics with more lenient weighting
        quality = (
            0.2 * resolution_score +
            0.3 * brightness_score +
            0.2 * contrast_score +
            0.3 * sharpness_score
        )
        
        # Boost overall score to be more forgiving
        quality = min(1.0, quality * 1.3)
        
        self.state.update_belief("image_quality", quality)
        return quality
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main autonomous processing method.
        Agent decides strategy and executes preprocessing.
        """
        self.update_status("Analyzing")
        
        image = input_data.get("image")
        
        # Agent makes autonomous decision
        action = self.decide_action({"image": image})
        
        # Even if quality is extremely low, try enhanced preprocessing instead of rejecting
        if action == "request_better_image":
            self.log("Very low quality detected, but will attempt enhanced preprocessing.", "WARN")
            action = "enhanced_preprocessing"  # Override rejection
        
        # Choose preprocessing strategy
        strategy = "enhanced" if action == "enhanced_preprocessing" else "standard"
        
        # Execute preprocessing
        self.log(f"Executing {strategy} preprocessing strategy", "INFO")
        result = self._execute_preprocessing(image, strategy)
        
        # Assess confidence in result
        confidence = self.assess_confidence(result)
        self.state.confidence = confidence
        
        # If low confidence, agent requests assistance
        if self.should_request_help(confidence):
            self.log(f"Low confidence ({confidence:.2f}). May need manual review.", "WARN")
            await self.request_assistance("DiagnosticianAgent", "verify_leaf_isolation", result)
        
        # Publish event for downstream agents
        await self.publish_event("image_preprocessed", result, priority=7)
        
        self.update_status("Complete")
        self.state.record_action("preprocess_image", result)
        
        return result
    
    def _execute_preprocessing(self, image: np.ndarray, strategy: str) -> Dict[str, Any]:
        """Execute preprocessing based on chosen strategy"""
        
        if strategy == "enhanced":
            return self._enhanced_preprocessing(image)
        else:
            return self._standard_preprocessing(image)
    
    def _standard_preprocessing(self, image: np.ndarray) -> Dict[str, Any]:
        """Standard preprocessing pipeline"""
        h, w = image.shape[:2]
        
        # Isolate leaf
        iso = self._isolate_leaf(image)
        
        return {
            "original_image": image,
            "processed_image": iso["leaf_isolated"],
            "leaf_isolated": iso["leaf_isolated"],
            "mask": iso["mask"],
            "leaf_area_percentage": iso["leaf_area_percentage"],
            "dimensions": f"{w}x{h}",
            "preprocessing_status": "Success",
            "strategy_used": "standard",
            "confidence": self.state.confidence
        }
    
    def _enhanced_preprocessing(self, image: np.ndarray) -> Dict[str, Any]:
        """Enhanced preprocessing with additional steps"""
        h, w = image.shape[:2]
        
        # Apply CLAHE enhancement first
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        lab[:, :, 0] = clahe.apply(lab[:, :, 0])
        enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Isolate leaf from enhanced image
        iso = self._isolate_leaf(enhanced)
        
        return {
            "original_image": image,
            "processed_image": iso["leaf_isolated"],
            "leaf_isolated": iso["leaf_isolated"],
            "mask": iso["mask"],
            "leaf_area_percentage": iso["leaf_area_percentage"],
            "dimensions": f"{w}x{h}",
            "preprocessing_status": "Success",
            "strategy_used": "enhanced",
            "confidence": self.state.confidence
        }
    
    def _isolate_leaf(self, image: np.ndarray) -> Dict[str, Any]:
        """Isolate leaf from background"""
        # HSV thresholding for green regions
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        lower = np.array([25, 30, 30])
        upper = np.array([95, 255, 255])
        mask = cv2.inRange(hsv, lower, upper)
        
        # Morphological cleanup
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
        
        # Leaf-isolated image
        leaf = cv2.bitwise_and(image, image, mask=mask)
        
        # Compute area percentage
        total = mask.size
        leaf_pixels = int(np.count_nonzero(mask))
        leaf_area_percentage = round(leaf_pixels / total * 100, 1)
        
        return {
            "mask": mask,
            "leaf_isolated": leaf,
            "leaf_area_percentage": leaf_area_percentage,
        }
    
    def assess_confidence(self, result: Any) -> float:
        """
        Assess confidence in preprocessing result.
        Agent uses this to decide if help is needed.
        """
        leaf_area = result.get("leaf_area_percentage", 0)
        
        # Confidence based on leaf area detected
        if leaf_area > 30:
            confidence = 0.9
        elif leaf_area > 15:
            confidence = 0.7
        elif leaf_area > 5:
            confidence = 0.5
        else:
            confidence = 0.3
        
        return confidence
