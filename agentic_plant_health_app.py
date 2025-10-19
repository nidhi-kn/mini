"""
Agentic AI Plant Health System - Core Agents
Defines ObserverAgent, DiagnosticianAgent, StrategistAgent, AgenticOrchestrator
for the Farmer role used by dual_role_agentic_app.py.

This implementation focuses on being immediately runnable.
Observer and Diagnostician implement classical-vision heuristics and generate
explainable overlays; Strategist flattens outputs from EnhancedStrategistAgent.
"""

from __future__ import annotations

import numpy as np
import cv2
from datetime import datetime
from typing import Dict, Any

# Use the enhanced strategist for evidence-based plans
try:
    from enhanced_strategist import EnhancedStrategistAgent
except Exception:
    EnhancedStrategistAgent = None  # Graceful fallback


class ObserverAgent:
    """Preprocess image, isolate leaf, compute basic metrics."""

    def __init__(self) -> None:
        self.name = "Observer Agent"
        self.status = "Initialized"

    def _isolate_leaf(self, image_bgr: np.ndarray) -> Dict[str, Any]:
        # Convert to HSV and threshold green-ish regions
        hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)
        # Broad green range; can be tuned
        lower = np.array([25, 30, 30])
        upper = np.array([95, 255, 255])
        mask = cv2.inRange(hsv, lower, upper)

        # Morphological cleanup
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

        # Leaf-isolated image
        leaf = cv2.bitwise_and(image_bgr, image_bgr, mask=mask)

        # Compute area percentage
        total = mask.size
        leaf_pixels = int(np.count_nonzero(mask))
        leaf_area_percentage = round(leaf_pixels / total * 100, 1)

        return {
            "mask": mask,
            "leaf_isolated": leaf,
            "leaf_area_percentage": leaf_area_percentage,
        }

    def observe_and_preprocess(self, image_bgr: np.ndarray) -> Dict[str, Any]:
        self.status = "Observing"
        h, w = image_bgr.shape[:2]

        iso = self._isolate_leaf(image_bgr)

        result = {
            "original_image": image_bgr,
            "processed_image": iso["leaf_isolated"],
            "leaf_isolated": iso["leaf_isolated"],
            "mask": iso["mask"],
            "leaf_area_percentage": iso["leaf_area_percentage"],
            "dimensions": f"{w}x{h}",
            "preprocessing_status": "Success",
        }

        self.status = "Complete"
        return result


class DiagnosticianAgent:
    """Produce diagnosis, confidence, health score, and visual Grad-CAM-like overlays.

    For immediate usability, we compute a pseudo heatmap from image edges/texture
    and derive affected area heuristically from the mask complement.
    """

    def __init__(self) -> None:
        self.name = "Diagnostician Agent"
        self.status = "Initialized"

    def _pseudo_gradcam(self, image_bgr: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Improved Grad-CAM visualization highlighting disease areas.
        Detects color anomalies (yellowing/browning) and texture changes.
        """
        # Convert to different color spaces
        hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)
        gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
        
        # Color-based anomaly (non-green areas)
        hue = hsv[:, :, 0]
        saturation = hsv[:, :, 1]
        green_mask = ((hue >= 35) & (hue <= 85)).astype(np.float32)
        color_anomaly = 1.0 - green_mask
        sat_anomaly = (255 - saturation).astype(np.float32) / 255.0
        
        # Texture-based anomaly
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        texture_map = np.abs(laplacian).astype(np.float32)
        texture_map = cv2.GaussianBlur(texture_map, (15, 15), 0)
        texture_norm = cv2.normalize(texture_map, None, 0, 1, cv2.NORM_MINMAX)
        
        # Edge detection
        edges = cv2.Canny(gray, 50, 150)
        edges = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=1)
        edges = cv2.GaussianBlur(edges, (11, 11), 0)
        edges_norm = edges.astype(np.float32) / 255.0
        
        # Combine anomaly maps
        combined = (
            color_anomaly * 0.4 +
            sat_anomaly * 0.3 +
            texture_norm * 0.2 +
            edges_norm * 0.1
        )
        
        combined = cv2.normalize(combined, None, 0, 1, cv2.NORM_MINMAX)
        combined = np.power(combined, 0.7)
        combined = cv2.GaussianBlur(combined, (21, 21), 0)
        
        # Build heatmap
        heatmap = (combined * 255).astype(np.uint8)
        heatmap_color = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

        # Overlay on original
        overlay = cv2.addWeighted(image_bgr, 0.5, heatmap_color, 0.5, 0)
        return {"heatmap": heatmap_color, "overlay": overlay}

    def diagnose_holistically(self, preprocessed: Dict[str, Any]) -> Dict[str, Any]:
        self.status = "Diagnosing"
        img = preprocessed["original_image"]
        mask = preprocessed["mask"]

        # Heuristic affected area: assume masked area is healthy leaf;
        # damaged area ~ leaf area minus contiguous smooth zones.
        leaf_pct = float(preprocessed["leaf_area_percentage"])  # 0..100
        # Use image variance inside the leaf mask as a proxy for damage
        masked_gray = cv2.cvtColor(preprocessed["leaf_isolated"], cv2.COLOR_BGR2GRAY)
        var = float(np.var(masked_gray[mask > 0])) if np.count_nonzero(mask) else 0.0

        # Map variance to affected area (heuristic scaling)
        affected_area = max(0.0, min(100.0, (var / 255.0) * 75.0))
        # Also ensure we don't exceed overall leaf area
        affected_area = round(min(affected_area, leaf_pct), 1)

        # Health score inversely proportional to affected area
        health_score = round(max(0.0, 100.0 - affected_area), 1)

        # Rough label selection based on affected area
        if affected_area > 55:
            diagnosis_label = "Tomato: Late Blight"
        elif affected_area > 30:
            diagnosis_label = "Tomato: Septoria Leaf Spot"
        elif leaf_pct < 15:
            diagnosis_label = "Leaf: Low Visibility (Retake Photo)"
        else:
            diagnosis_label = "Plant: Healthy"

        # Confidence heuristic
        if "Healthy" in diagnosis_label:
            confidence = 90.0 if affected_area < 10 else 75.0
        else:
            confidence = 70.0 + min(25.0, affected_area * 0.4)
        confidence = round(confidence, 2)

        # Severity bucket
        if affected_area >= 60:
            severity = "High"
        elif affected_area >= 30:
            severity = "Medium"
        else:
            severity = "Low"

        cam = self._pseudo_gradcam(img)

        # Build top-5 predictions list (heuristic/illustrative)
        conf_main = confidence
        conf_2 = round(max(0.0, conf_main - 8.5), 2)
        conf_3 = round(max(0.0, conf_main - 15.0), 2)
        top5 = [
            {"class": diagnosis_label, "confidence": conf_main},
            {"class": "Tomato: Early Blight", "confidence": conf_2},
            {"class": "Tomato: Leaf Mold", "confidence": conf_3},
            {"class": "Nutrient Deficiency: Nitrogen", "confidence": max(5.0, conf_3 - 10)},
            {"class": "Plant: Healthy", "confidence": max(3.0, 100 - conf_main - 10)},
        ]

        result = {
            "diagnosis": diagnosis_label,
            "confidence": round(confidence, 2),
            "affected_area_percentage": affected_area,
            "health_score": health_score,
            "disease_severity": severity,
            "gradcam_heatmap": cam["heatmap"],
            "gradcam_overlay": cam["overlay"],
            "confidence_scores": top5,
            "analysis_timestamp": datetime.now().isoformat(),
            "diagnostic_status": "Success",
        }

        self.status = "Complete"
        return result


class StrategistAgent:
    """Flattened, farmer-facing strategy built on EnhancedStrategistAgent when available."""

    def __init__(self) -> None:
        self.name = "Strategist Agent"
        self.status = "Initialized"
        self._enhanced = EnhancedStrategistAgent() if EnhancedStrategistAgent else None

    def formulate_strategy(self, diagnostic_report: Dict[str, Any]) -> Dict[str, Any]:
        self.status = "Planning"

        if self._enhanced:
            enriched = self._enhanced.formulate_strategy(diagnostic_report)
            risk = enriched.get("risk_assessment", {})
            treat = enriched.get("treatment_strategy", {})
            timeline = treat.get("timeline", {
                "immediate": "Begin treatment ASAP",
                "week_1": "Monitor and re-apply if needed",
                "week_2": "Assess recovery",
                "long_term": "Improve cultural practices",
            })
            prevention = treat.get("prevention", "Maintain good cultural practices and sanitation.")

            flattened = {
                "risk_level": risk.get("risk_level", "Low"),
                "risk_score": risk.get("risk_score", 20),
                "actionable_advice": treat.get("treatment", "Follow recommended best practices."),
                "prevention_measures": prevention,
                "treatment_timeline": timeline,
                "economic_impact": enriched.get("economic_impact", {}),
                "strategy_timestamp": enriched.get("strategy_timestamp", datetime.now().isoformat()),
                "strategy_status": "Success",
            }
        else:
            # Fallback lightweight plan
            severity = diagnostic_report.get("disease_severity", "Low")
            if severity == "High":
                risk_level = "High"
                advice = "Apply systemic fungicide today; remove severely infected leaves; sanitize tools."
            elif severity == "Medium":
                risk_level = "Medium"
                advice = "Apply copper fungicide; improve air circulation; avoid overhead watering."
            else:
                risk_level = "Low"
                advice = "Monitor weekly; maintain nutrition and watering; remove any new spots promptly."

            flattened = {
                "risk_level": risk_level,
                "risk_score": 60 if risk_level == "High" else 40 if risk_level == "Medium" else 20,
                "actionable_advice": advice,
                "prevention_measures": "Sanitation, proper spacing, water at soil level, crop rotation.",
                "treatment_timeline": {
                    "immediate": "Implement above actions",
                    "week_1": "Re-apply treatment if symptoms persist",
                    "week_2": "Assess improvement and adjust",
                    "long_term": "Adopt preventive program",
                },
                "economic_impact": {
                    "impact_level": "Mild" if risk_level == "Low" else "Moderate" if risk_level == "Medium" else "Severe",
                    "estimated_yield_loss": f"{min(80, max(5, int(diagnostic_report.get('affected_area_percentage', 10) * 1.2)))}%",
                    "treatment_cost": "Low" if risk_level == "Low" else "Medium" if risk_level == "Medium" else "High",
                    "cost_benefit": "Treatment recommended" if risk_level != "Low" else "Monitor and assess",
                    "long_term_implications": "Reduced yield risk with proper management",
                },
                "strategy_timestamp": datetime.now().isoformat(),
                "strategy_status": "Success",
            }

        self.status = "Complete"
        return flattened


class AgenticOrchestrator:
    """Coordinates Observer → Diagnostician → Strategist pipeline."""

    def __init__(self) -> None:
        self.name = "Agentic Orchestrator"

    def process_plant_image(self, image_bgr: np.ndarray) -> Dict[str, Any]:
        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

        observer = ObserverAgent()
        diagnostician = DiagnosticianAgent()
        strategist = StrategistAgent()

        preprocessed = observer.observe_and_preprocess(image_bgr)
        diagnosis = diagnostician.diagnose_holistically(preprocessed)
        strategy = strategist.formulate_strategy(diagnosis)

        return {
            "session_id": session_id,
            "preprocessing": preprocessed,
            "diagnosis": diagnosis,
            "strategy": strategy,
            "agent_status": {
                "observer": observer.status,
                "diagnostician": diagnostician.status,
                "strategist": strategist.status,
            },
        }


# Optional: allow standalone quick test
if __name__ == "__main__":
    # Simple dry run with a synthetic leaf-like image
    img = np.zeros((300, 300, 3), dtype=np.uint8)
    cv2.circle(img, (150, 150), 110, (0, 200, 0), -1)

    orch = AgenticOrchestrator()
    out = orch.process_plant_image(img)
    print("Session:", out["session_id"]) 
    print("Diagnosis:", out["diagnosis"]["diagnosis"], out["diagnosis"]["confidence"]) 
    print("Risk:", out["strategy"]["risk_level"], "Advice:", out["strategy"]["actionable_advice"][:60], "...")
