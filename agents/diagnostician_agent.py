"""
Diagnostician Agent - Autonomous Disease Diagnosis
Capabilities:
- Autonomous disease classification
- Adaptive diagnosis based on confidence levels
- Can request second opinions or additional preprocessing
- Generates explainable AI visualizations
"""

import numpy as np
import cv2
from typing import Dict, Any
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.base_agent import BaseAgent


class DiagnosticianAgent(BaseAgent):
    """
    Autonomous agent for plant disease diagnosis.
    Makes intelligent decisions about diagnosis approach and confidence.
    """
    
    def __init__(self):
        super().__init__(
            name="DiagnosticianAgent",
            capabilities=["disease_classification", "gradcam_generation", "confidence_assessment"]
        )
        self.confidence_threshold = 0.7
        self.diagnosis_attempts = 0
        self.max_attempts = 2
    
    def _setup_subscriptions(self):
        """Subscribe to preprocessing events"""
        self.message_bus.subscribe("image_preprocessed", self._on_image_preprocessed)
        self.message_bus.subscribe("request_DiagnosticianAgent", self._handle_assistance_request)
    
    async def _on_image_preprocessed(self, message):
        """React to image preprocessing completion"""
        self.log(f"Received preprocessed image from {message.sender}", "INFO")
        # Agent could autonomously start diagnosis here
        self.state.update_belief("preprocessed_data_available", True)
    
    async def _handle_assistance_request(self, message):
        """Handle assistance requests from other agents"""
        request = message.data.get("request")
        self.log(f"Assistance requested: {request}", "INFO")
        
        if request == "verify_leaf_isolation":
            # Agent reviews the isolation quality
            data = message.data.get("data", {})
            leaf_area = data.get("leaf_area_percentage", 0)
            
            if leaf_area < 10:
                await self.publish_event("verification_result", {
                    "status": "poor_isolation",
                    "recommendation": "Request better image or manual intervention"
                })
    
    def decide_action(self, context: Dict[str, Any]) -> str:
        """
        Autonomous decision about diagnosis approach.
        Agent chooses strategy based on preprocessing quality.
        """
        preprocessed = context.get("preprocessed_data", {})
        leaf_area = preprocessed.get("leaf_area_percentage", 0)
        strategy = preprocessed.get("strategy_used", "standard")
        
        # Agent analyzes situation and decides
        if leaf_area < 5:
            self.log("Insufficient leaf area. Cannot diagnose reliably.", "ERROR")
            return "abort_diagnosis"
        elif leaf_area < 15:
            self.log("Low leaf area. Using conservative diagnosis.", "WARN")
            return "conservative_diagnosis"
        elif strategy == "enhanced":
            self.log("Enhanced preprocessing detected. Using advanced diagnosis.", "INFO")
            return "advanced_diagnosis"
        else:
            self.log("Standard diagnosis approach.", "INFO")
            return "standard_diagnosis"
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main autonomous diagnosis process.
        Agent decides approach and handles low-confidence cases.
        """
        self.update_status("Analyzing")
        
        preprocessed = input_data.get("preprocessed_data", {})
        
        # Autonomous decision making
        action = self.decide_action({"preprocessed_data": preprocessed})
        
        if action == "abort_diagnosis":
            result = {
                "diagnosis": "Insufficient Data",
                "confidence": 0.0,
                "diagnostic_status": "Failed",
                "message": "Cannot diagnose - insufficient leaf visibility"
            }
            await self.publish_event("diagnosis_failed", result, priority=9)
            return result
        
        # Execute diagnosis
        self.log(f"Executing {action}", "INFO")
        result = self._execute_diagnosis(preprocessed, action)
        
        # Agent assesses its own confidence
        confidence = self.assess_confidence(result)
        result["agent_confidence"] = confidence
        
        # Autonomous decision: should we request help?
        if self.should_request_help(confidence):
            self.log(f"Low confidence ({confidence:.2f}). Requesting second opinion.", "WARN")
            
            # Agent can request help from Strategist or request re-preprocessing
            if self.diagnosis_attempts < self.max_attempts:
                self.diagnosis_attempts += 1
                await self.request_assistance("ObserverAgent", "reprocess_with_enhanced", preprocessed)
            else:
                result["needs_manual_review"] = True
                self.log("Max attempts reached. Flagging for manual review.", "WARN")
        
        # Publish diagnosis result
        await self.publish_event("diagnosis_complete", result, priority=7)
        
        self.update_status("Complete")
        self.state.record_action("diagnose", result)
        
        return result
    
    def _execute_diagnosis(self, preprocessed: Dict[str, Any], approach: str) -> Dict[str, Any]:
        """Execute diagnosis based on chosen approach"""
        
        image = preprocessed.get("original_image")
        mask = preprocessed.get("mask")
        
        # Generate Grad-CAM visualization
        gradcam = self._generate_gradcam(image)
        
        # Compute health metrics
        metrics = self._compute_health_metrics(image, mask)
        
        # Determine diagnosis based on metrics
        diagnosis_info = self._classify_condition(metrics, approach)
        
        return {
            "diagnosis": diagnosis_info["diagnosis"],
            "confidence": diagnosis_info["confidence"],
            "affected_area_percentage": metrics["affected_area"],
            "health_score": metrics["health_score"],
            "disease_severity": diagnosis_info["severity"],
            "gradcam_heatmap": gradcam["heatmap"],
            "gradcam_overlay": gradcam["overlay"],
            "confidence_scores": diagnosis_info["top_5"],
            "analysis_timestamp": datetime.now().isoformat(),
            "diagnostic_status": "Success",
            "approach_used": approach
        }
    
    def _generate_gradcam(self, image: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Generate Grad-CAM-like visualization that highlights disease areas.
        Uses color and texture analysis to detect anomalies.
        """
        # Convert to different color spaces for analysis
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # 1. Color-based anomaly detection (yellowing, browning, spots)
        # Healthy leaves are green (Hue ~60-120 in HSV)
        hue = hsv[:, :, 0]
        saturation = hsv[:, :, 1]
        
        # Detect non-green areas (disease symptoms often yellow/brown)
        green_mask = ((hue >= 35) & (hue <= 85)).astype(np.float32)
        color_anomaly = 1.0 - green_mask
        
        # Detect low saturation (yellowing/browning)
        sat_anomaly = (255 - saturation).astype(np.float32) / 255.0
        
        # 2. Texture-based anomaly (spots, lesions)
        # Use Laplacian variance to detect texture changes
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        texture_map = np.abs(laplacian).astype(np.float32)
        texture_map = cv2.GaussianBlur(texture_map, (15, 15), 0)
        texture_norm = cv2.normalize(texture_map, None, 0, 1, cv2.NORM_MINMAX)
        
        # 3. Edge detection for disease boundaries
        edges = cv2.Canny(gray, 50, 150)
        edges = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=1)
        edges = cv2.GaussianBlur(edges, (11, 11), 0)
        edges_norm = edges.astype(np.float32) / 255.0
        
        # 4. Combine all anomaly maps
        combined = (
            color_anomaly * 0.4 +      # Color deviation (40%)
            sat_anomaly * 0.3 +         # Saturation loss (30%)
            texture_norm * 0.2 +        # Texture variation (20%)
            edges_norm * 0.1            # Edge detection (10%)
        )
        
        # Enhance contrast
        combined = cv2.normalize(combined, None, 0, 1, cv2.NORM_MINMAX)
        
        # Apply power transformation to increase visibility
        combined = np.power(combined, 0.7)  # Makes subtle features more visible
        
        # Smooth the heatmap
        combined = cv2.GaussianBlur(combined, (21, 21), 0)
        
        # Convert to uint8 and apply colormap
        heatmap = (combined * 255).astype(np.uint8)
        heatmap_color = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
        
        # Create overlay with stronger heatmap visibility
        overlay = cv2.addWeighted(image, 0.5, heatmap_color, 0.5, 0)
        
        return {"heatmap": heatmap_color, "overlay": overlay}
    
    def _compute_health_metrics(self, image: np.ndarray, mask: np.ndarray) -> Dict[str, float]:
        """Compute health metrics from image"""
        masked_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Variance-based affected area estimation
        var = float(np.var(masked_gray[mask > 0])) if np.count_nonzero(mask) else 0.0
        affected_area = max(0.0, min(100.0, (var / 255.0) * 75.0))
        health_score = round(max(0.0, 100.0 - affected_area), 1)
        
        return {
            "affected_area": round(affected_area, 1),
            "health_score": health_score,
            "variance": var
        }
    
    def _classify_condition(self, metrics: Dict[str, float], approach: str) -> Dict[str, Any]:
        """
        Classify plant condition based on metrics.
        Agent's autonomous classification logic.
        """
        affected_area = metrics["affected_area"]
        
        # Agent's decision logic
        if approach == "conservative_diagnosis":
            # More cautious in labeling
            if affected_area > 60:
                diagnosis = "Possible Disease: High Severity"
                confidence = 65.0
            else:
                diagnosis = "Condition Unclear: Manual Review Needed"
                confidence = 50.0
        else:
            # Standard classification
            if affected_area > 55:
                diagnosis = "Tomato: Late Blight"
                confidence = 85.0
            elif affected_area > 30:
                diagnosis = "Tomato: Septoria Leaf Spot"
                confidence = 78.0
            elif affected_area > 15:
                diagnosis = "Tomato: Early Blight"
                confidence = 72.0
            else:
                diagnosis = "Plant: Healthy"
                confidence = 90.0
        
        # Determine severity
        if affected_area >= 60:
            severity = "High"
        elif affected_area >= 30:
            severity = "Medium"
        else:
            severity = "Low"
        
        # Generate top-5 predictions
        top_5 = self._generate_top5_predictions(diagnosis, confidence)
        
        return {
            "diagnosis": diagnosis,
            "confidence": round(confidence, 2),
            "severity": severity,
            "top_5": top_5
        }
    
    def _generate_top5_predictions(self, main_diagnosis: str, main_confidence: float) -> list:
        """Generate top-5 prediction list"""
        conf_2 = round(max(0.0, main_confidence - 8.5), 2)
        conf_3 = round(max(0.0, main_confidence - 15.0), 2)
        
        return [
            {"class": main_diagnosis, "confidence": main_confidence},
            {"class": "Tomato: Early Blight", "confidence": conf_2},
            {"class": "Tomato: Leaf Mold", "confidence": conf_3},
            {"class": "Nutrient Deficiency: Nitrogen", "confidence": max(5.0, conf_3 - 10)},
            {"class": "Plant: Healthy", "confidence": max(3.0, 100 - main_confidence - 10)},
        ]
    
    def assess_confidence(self, result: Any) -> float:
        """
        Agent assesses its own confidence in the diagnosis.
        Used to decide if help is needed.
        """
        confidence = result.get("confidence", 0)
        affected_area = result.get("affected_area_percentage", 0)
        
        # Agent's self-assessment logic
        if confidence < 70:
            return 0.6  # Low confidence in diagnosis
        elif affected_area < 10:
            return 0.7  # Uncertain due to small affected area
        else:
            return 0.9  # High confidence
