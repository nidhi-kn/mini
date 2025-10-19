"""
Strategist Agent - Autonomous Treatment Strategy Formulation
Capabilities:
- Autonomous risk assessment and prioritization
- Adaptive strategy based on severity and context
- Can escalate critical cases
- Integrates with enhanced strategist when available
"""

from typing import Dict, Any
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.base_agent import BaseAgent

# Try to import enhanced strategist
try:
    from enhanced_strategist import EnhancedStrategistAgent
    ENHANCED_AVAILABLE = True
except ImportError:
    ENHANCED_AVAILABLE = False


class StrategistAgent(BaseAgent):
    """
    Autonomous agent for treatment strategy formulation.
    Makes intelligent decisions about treatment urgency and approach.
    """
    
    def __init__(self):
        super().__init__(
            name="StrategistAgent",
            capabilities=["risk_assessment", "treatment_planning", "economic_analysis"]
        )
        self.enhanced_strategist = EnhancedStrategistAgent() if ENHANCED_AVAILABLE else None
        self.risk_thresholds = {
            "critical": 80,
            "high": 60,
            "medium": 30,
            "low": 0
        }
    
    def _setup_subscriptions(self):
        """Subscribe to diagnosis events"""
        self.message_bus.subscribe("diagnosis_complete", self._on_diagnosis_complete)
        self.message_bus.subscribe("request_StrategistAgent", self._handle_assistance_request)
    
    async def _on_diagnosis_complete(self, message):
        """React to diagnosis completion"""
        self.log(f"Received diagnosis from {message.sender}", "INFO")
        diagnosis_data = message.data
        
        # Agent autonomously assesses if immediate action needed
        severity = diagnosis_data.get("disease_severity", "Low")
        if severity == "High":
            self.log("High severity detected! Preparing emergency strategy.", "CRITICAL")
            # Agent autonomously escalates
            await self.publish_event("emergency_alert", {
                "severity": severity,
                "diagnosis": diagnosis_data.get("diagnosis"),
                "requires_immediate_action": True
            }, priority=10)
    
    async def _handle_assistance_request(self, message):
        """Handle assistance requests"""
        request = message.data.get("request")
        self.log(f"Assistance requested: {request}", "INFO")
    
    def decide_action(self, context: Dict[str, Any]) -> str:
        """
        Autonomous decision about strategy approach.
        Agent decides urgency and treatment intensity.
        """
        diagnosis_data = context.get("diagnosis_data", {})
        
        severity = diagnosis_data.get("disease_severity", "Low")
        affected_area = diagnosis_data.get("affected_area_percentage", 0)
        confidence = diagnosis_data.get("confidence", 0)
        
        # Agent's autonomous risk assessment
        risk_score = self._calculate_risk_score(severity, affected_area, confidence)
        
        # Agent makes decision
        if risk_score >= self.risk_thresholds["critical"]:
            self.log(f"Critical risk ({risk_score}). Emergency protocol activated.", "CRITICAL")
            return "emergency_strategy"
        elif risk_score >= self.risk_thresholds["high"]:
            self.log(f"High risk ({risk_score}). Aggressive treatment needed.", "WARN")
            return "aggressive_strategy"
        elif risk_score >= self.risk_thresholds["medium"]:
            self.log(f"Medium risk ({risk_score}). Standard treatment.", "INFO")
            return "standard_strategy"
        else:
            self.log(f"Low risk ({risk_score}). Preventive measures.", "INFO")
            return "preventive_strategy"
    
    def _calculate_risk_score(self, severity: str, affected_area: float, confidence: float) -> float:
        """
        Agent's autonomous risk calculation.
        Combines multiple factors to assess urgency.
        """
        # Severity weight
        severity_scores = {"High": 40, "Medium": 25, "Low": 10}
        severity_score = severity_scores.get(severity, 10)
        
        # Affected area weight
        area_score = min(40, affected_area * 0.5)
        
        # Confidence weight (low confidence = higher risk for farmer)
        confidence_penalty = max(0, (100 - confidence) * 0.2)
        
        total_risk = severity_score + area_score + confidence_penalty
        
        self.state.update_belief("current_risk_score", total_risk)
        
        return round(total_risk, 1)
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main autonomous strategy formulation.
        Agent decides treatment approach and can escalate if needed.
        """
        self.update_status("Planning")
        
        diagnosis_data = input_data.get("diagnosis_data", {})
        
        # Autonomous decision making
        action = self.decide_action({"diagnosis_data": diagnosis_data})
        
        # Execute strategy formulation
        self.log(f"Formulating {action}", "INFO")
        result = self._formulate_strategy(diagnosis_data, action)
        
        # Agent assesses confidence in strategy
        confidence = self.assess_confidence(result)
        result["strategy_confidence"] = confidence
        
        # If uncertain, agent can request validation
        if self.should_request_help(confidence, threshold=0.6):
            self.log(f"Uncertain about strategy ({confidence:.2f}). Requesting expert review.", "WARN")
            result["requires_expert_validation"] = True
        
        # Publish strategy
        await self.publish_event("strategy_complete", result, priority=6)
        
        self.update_status("Complete")
        self.state.record_action("formulate_strategy", result)
        
        return result
    
    def _formulate_strategy(self, diagnosis_data: Dict[str, Any], approach: str) -> Dict[str, Any]:
        """Formulate treatment strategy based on approach"""
        
        # Use enhanced strategist if available
        if self.enhanced_strategist:
            enhanced_result = self.enhanced_strategist.formulate_strategy(diagnosis_data)
            
            # Agent can override if approach is emergency
            if approach == "emergency_strategy":
                enhanced_result = self._apply_emergency_modifications(enhanced_result)
            
            # Flatten the structure for UI compatibility
            enhanced_result = self._flatten_enhanced_result(enhanced_result)
            
            return enhanced_result
        else:
            # Fallback strategy formulation
            return self._basic_strategy_formulation(diagnosis_data, approach)
    
    def _flatten_enhanced_result(self, enhanced_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Flatten enhanced strategist result for UI compatibility.
        Converts nested structure to flat structure.
        """
        flattened = {
            "strategy_timestamp": enhanced_result.get("strategy_timestamp"),
            "strategy_status": enhanced_result.get("strategy_status"),
        }
        
        # Flatten risk assessment
        if "risk_assessment" in enhanced_result:
            risk = enhanced_result["risk_assessment"]
            flattened["risk_level"] = risk.get("risk_level", "Unknown")
            flattened["risk_score"] = risk.get("risk_score", 0)
        
        # Flatten treatment strategy
        if "treatment_strategy" in enhanced_result:
            treatment = enhanced_result["treatment_strategy"]
            flattened["actionable_advice"] = treatment.get("treatment", "Follow recommended treatment")
            flattened["prevention_measures"] = treatment.get("prevention", "Follow best practices")
            flattened["treatment_timeline"] = treatment.get("timeline", {
                "immediate": "Begin treatment",
                "week_1": "Monitor progress",
                "week_2": "Reassess",
                "long_term": "Maintain practices"
            })
        
        # Copy economic impact
        if "economic_impact" in enhanced_result:
            flattened["economic_impact"] = enhanced_result["economic_impact"]
        
        # Copy other useful fields
        if "action_priorities" in enhanced_result:
            flattened["action_priorities"] = enhanced_result["action_priorities"]
        if "monitoring_plan" in enhanced_result:
            flattened["monitoring_plan"] = enhanced_result["monitoring_plan"]
        
        return flattened
    
    def _apply_emergency_modifications(self, strategy: Dict[str, Any]) -> Dict[str, Any]:
        """
        Agent autonomously modifies strategy for emergency cases.
        Overrides timeline with immediate actions.
        """
        # Update risk assessment
        if "risk_assessment" in strategy:
            strategy["risk_assessment"]["risk_level"] = "Critical"
            strategy["risk_assessment"]["risk_score"] = max(strategy["risk_assessment"].get("risk_score", 0), 85)
        
        # Modify treatment strategy for urgency
        if "treatment_strategy" in strategy:
            treatment = strategy["treatment_strategy"]
            if "timeline" in treatment:
                treatment["timeline"]["immediate"] = "URGENT: Apply systemic treatment immediately. Remove severely infected plants."
            if "treatment" in treatment:
                treatment["treatment"] = "EMERGENCY: " + treatment.get("treatment", "Immediate intervention required")
        
        # Flatten for compatibility (if needed)
        if "risk_assessment" in strategy:
            strategy["risk_level"] = strategy["risk_assessment"].get("risk_level", "Critical")
            strategy["risk_score"] = strategy["risk_assessment"].get("risk_score", 85)
        
        if "treatment_strategy" in strategy:
            strategy["actionable_advice"] = strategy["treatment_strategy"].get("treatment", "Emergency treatment required")
            if "timeline" in strategy["treatment_strategy"]:
                strategy["treatment_timeline"] = strategy["treatment_strategy"]["timeline"]
            if "prevention" in strategy["treatment_strategy"]:
                strategy["prevention_measures"] = strategy["treatment_strategy"]["prevention"]
        
        self.log("Emergency modifications applied to strategy.", "CRITICAL")
        
        return strategy
    
    def _basic_strategy_formulation(self, diagnosis_data: Dict[str, Any], approach: str) -> Dict[str, Any]:
        """Basic strategy when enhanced strategist not available"""
        
        severity = diagnosis_data.get("disease_severity", "Low")
        diagnosis = diagnosis_data.get("diagnosis", "Unknown")
        affected_area = diagnosis_data.get("affected_area_percentage", 0)
        
        # Determine risk level
        risk_score = self.state.beliefs.get("current_risk_score", 20)
        
        if risk_score >= 80:
            risk_level = "Critical"
        elif risk_score >= 60:
            risk_level = "High"
        elif risk_score >= 30:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        # Generate advice based on approach
        advice = self._generate_advice(approach, diagnosis)
        timeline = self._generate_timeline(approach)
        prevention = self._generate_prevention(diagnosis)
        
        return {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "actionable_advice": advice,
            "prevention_measures": prevention,
            "treatment_timeline": timeline,
            "economic_impact": self._estimate_economic_impact(risk_level, affected_area),
            "strategy_timestamp": datetime.now().isoformat(),
            "strategy_status": "Success",
            "approach_used": approach
        }
    
    def _generate_advice(self, approach: str, diagnosis: str) -> str:
        """Generate treatment advice based on approach"""
        advice_map = {
            "emergency_strategy": "CRITICAL: Apply systemic fungicide immediately. Isolate affected plants. Remove severely infected leaves. Sanitize all tools.",
            "aggressive_strategy": "Apply copper-based fungicide every 3 days. Remove infected leaves. Improve air circulation. Avoid overhead watering.",
            "standard_strategy": "Apply fungicide weekly. Monitor daily. Remove affected leaves. Maintain proper spacing.",
            "preventive_strategy": "Monitor weekly. Ensure good cultural practices. Apply preventive fungicide if needed."
        }
        return advice_map.get(approach, "Follow standard plant care practices.")
    
    def _generate_timeline(self, approach: str) -> Dict[str, str]:
        """Generate treatment timeline"""
        if approach == "emergency_strategy":
            return {
                "immediate": "Apply systemic treatment NOW. Remove infected material.",
                "week_1": "Re-apply treatment every 2-3 days. Monitor intensively.",
                "week_2": "Continue treatment. Assess plant recovery.",
                "long_term": "Implement strict sanitation. Consider resistant varieties."
            }
        elif approach == "aggressive_strategy":
            return {
                "immediate": "Begin treatment today. Remove affected leaves.",
                "week_1": "Re-apply treatment. Improve conditions.",
                "week_2": "Assess improvement. Adjust treatment if needed.",
                "long_term": "Maintain preventive program."
            }
        else:
            return {
                "immediate": "Start recommended treatment.",
                "week_1": "Monitor and re-apply as needed.",
                "week_2": "Assess recovery.",
                "long_term": "Maintain good cultural practices."
            }
    
    def _generate_prevention(self, diagnosis: str) -> str:
        """Generate prevention measures"""
        return "Practice crop rotation. Ensure proper spacing. Water at soil level. Remove plant debris. Sanitize tools regularly."
    
    def _estimate_economic_impact(self, risk_level: str, affected_area: float) -> Dict[str, Any]:
        """Estimate economic impact"""
        impact_levels = {"Critical": "Severe", "High": "High", "Medium": "Moderate", "Low": "Mild"}
        yield_loss = min(80, max(5, int(affected_area * 1.5)))
        
        return {
            "impact_level": impact_levels.get(risk_level, "Mild"),
            "estimated_yield_loss": f"{yield_loss}%",
            "treatment_cost": risk_level,
            "cost_benefit": "Treatment recommended" if risk_level != "Low" else "Monitor and assess",
            "long_term_implications": "Reduced yield risk with proper management"
        }
    
    def assess_confidence(self, result: Any) -> float:
        """
        Agent assesses confidence in formulated strategy.
        """
        risk_level = result.get("risk_level", "Low")
        
        # High confidence in emergency cases (clear action needed)
        if risk_level == "Critical":
            return 0.95
        elif risk_level == "High":
            return 0.85
        elif risk_level == "Medium":
            return 0.8
        else:
            return 0.75
