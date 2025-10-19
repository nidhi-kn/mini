# 🌿 Agentic AI Plant Health System

A cutting-edge **Session-Based Agentic AI System** for holistic plant health diagnosis with **Explainable AI (XAI)**.

## 🏗️ Architecture: 3-Agent Orchestration System

| Agent | Role | Core Responsibilities |
|-------|------|----------------------|
| **🔍 Observer Agent** | Perception & Preprocessing | Image preprocessing, background removal, leaf isolation |
| **🔬 Diagnostician Agent** | Holistic Analysis & XAI | Disease classification, Grad-CAM visualization, health scoring |
| **🎯 Strategist Agent** | Action Planning & Recommendations | Treatment recommendations, risk assessment, timeline planning |

## ✨ Key Features

- **🔬 Holistic Diagnosis**: 38+ plant conditions including diseases and nutrient deficiencies
- **🎨 Explainable AI**: Grad-CAM visualizations showing decision-making process
- **🎯 Actionable Insights**: Treatment timelines and prevention measures
- **📈 Progress Tracking**: Treatment timelines and recovery monitoring
- **📊 Risk Assessment**: Intelligent risk scoring and classification
- **🌐 Modern UI**: Beautiful Streamlit interface with responsive design

## 🚀 Quick Start

### Option 1: Automated Launch (Recommended)
```bash
python quick_start.py
```

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python -m streamlit run agentic_plant_health_app.py
```

### Option 3: Windows Batch File
```bash
# Double-click or run:
run_app.bat
```

### 3. Access the Interface
Open your browser and navigate to: `http://localhost:8501`

## 🔧 Troubleshooting

### Common Issues:

**1. "streamlit command not found"**
```bash
# Use Python module instead:
python -m streamlit run agentic_plant_health_app.py
```

**2. Import errors**
```bash
# Install dependencies:
pip install streamlit numpy opencv-python pillow matplotlib
```

**3. Port already in use**
```bash
# Use different port:
python -m streamlit run agentic_plant_health_app.py --server.port 8502
```

**4. Unicode errors on Windows**
```bash
# Set encoding:
set PYTHONIOENCODING=utf-8
python -m streamlit run agentic_plant_health_app.py
```

## 📋 Supported Plant Conditions

### Diseases
- Early Blight, Late Blight, Leaf Mold
- Septoria Leaf Spot, Target Spot
- Yellow Leaf Curl Virus, Mosaic Virus
- Bacterial Spot, Apple Scab, Black Rot
- Powdery Mildew, Common Rust
- And many more...

### Nutrient Deficiencies
- Nitrogen Deficiency
- Phosphorus Deficiency
- Potassium Deficiency

### Supported Crops
- Tomato, Potato, Corn, Pepper
- Apple, Grape, Strawberry
- Peach, Cherry, Soybean

## 🔬 How It Works

### Stage 1: Observer Agent
1. **Background Removal**: Uses HSV color space masking
2. **Leaf Isolation**: Morphological operations to clean and isolate leaf area
3. **Preprocessing**: Resizes to 224x224 and normalizes for neural network input

### Stage 2: Diagnostician Agent
1. **Classification**: Simulated MobileNetV2 architecture with realistic probability distributions
2. **Grad-CAM Generation**: Creates explainable heatmaps showing important regions
3. **Quantification**: Calculates affected area percentage using color segmentation
4. **Health Scoring**: Comprehensive health assessment (0-100 scale)

### Stage 3: Strategist Agent
1. **Action Planning**: Maps diagnosis to specific treatment recommendations
2. **Risk Assessment**: Calculates risk scores based on multiple factors
3. **Timeline Generation**: Creates treatment schedules
4. **Session Tracking**: Maintains analysis history and audit trails

## 🎯 Usage Instructions

1. **Upload Image**: Click "Upload Plant Leaf Image" and select a clear leaf photo
2. **Analyze**: Click "🔬 Analyze Plant Health" to start the 3-agent workflow
3. **Review Results**: 
   - View Grad-CAM heatmap for visual explanation
   - Check diagnosis confidence and health score
   - Read actionable treatment recommendations
   - Follow the treatment timeline
4. **Track Progress**: Monitor treatment effectiveness over time

## 🔧 Technical Implementation

### Simulated AI Models
- **Feature Maps**: 7x7x1280 simulated MobileNetV2 final conv layer
- **Grad-CAM**: Realistic gradient simulation with spatial hot spots
- **Classification**: Probabilistic distributions with confidence scoring

### Image Processing Pipeline
- **HSV Color Space**: For robust background removal
- **Morphological Operations**: Cleaning and noise reduction
- **Multi-mask Approach**: Captures healthy, diseased, and deficient areas

### Session Management
- **Session Tracking**: Unique session IDs for each analysis
- **Timestamp Recording**: Detailed analysis timestamps
- **History Maintenance**: Treatment progress tracking

## 📊 Output Components

### Diagnostic Report
- Primary diagnosis with confidence percentage
- Affected area quantification
- Overall health score (0-100)
- Top 5 alternative predictions

### Visual Evidence
- Original image display
- Grad-CAM heatmap overlay
- Color-coded risk indicators

### Strategic Recommendations
- Immediate action items
- Week-by-week treatment timeline
- Long-term prevention measures
- Risk level assessment

### Session Information
- Unique session ID for analysis tracking
- Detailed timestamps for all operations
- Treatment progress monitoring

## 🔬 Academic Novelty

This system demonstrates several cutting-edge concepts:

1. **Agentic AI Architecture**: Multi-agent collaboration for complex tasks
2. **Explainable AI Integration**: Grad-CAM for transparent decision-making
3. **Holistic Plant Health**: Combined disease and nutrient analysis
4. **Session-Based Analysis**: Stateful processing with progress tracking
5. **Session-Based Processing**: Stateful analysis with audit trails

## 🛠️ Development Notes

- **Single File Architecture**: Complete system in one Python file
- **Simulated Models**: No training required - uses realistic simulations
- **Modular Design**: Each agent is independently testable
- **Scalable Framework**: Easy to extend with additional plant conditions

## 📈 Future Enhancements

- Real model training with plant disease datasets
- Mobile app integration
- IoT sensor data integration
- Multi-language support
- Advanced session management
- Real-time monitoring capabilities

## 🎓 Educational Value

Perfect for:
- AI/ML course projects
- Computer vision demonstrations
- Explainable AI research
- Agricultural technology studies
- Session-based agricultural AI systems

---

**Built with**: Python, Streamlit, OpenCV, NumPy, Matplotlib
**License**: Educational Use
**Author**: Agentic AI Research Team
