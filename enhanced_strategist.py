"""
Enhanced Strategist Agent for Agentic Plant Health System
========================================================
Provides evidence-based treatment recommendations with risk assessment
and actionable strategies based on real model outputs.
"""

import numpy as np
from datetime import datetime
from typing import Dict, List, Tuple
import json

class EnhancedStrategistAgent:
    """Enhanced Strategist Agent with evidence-based recommendations"""
    
    def __init__(self):
        self.name = "Enhanced Strategist Agent"
        self.status = "Initialized"
        self.treatment_database = self._load_treatment_database()
        self.risk_assessment_model = self._initialize_risk_model()
        
    def _load_treatment_database(self) -> Dict:
        """Load comprehensive treatment database"""
        return {
            # Apple diseases
            "Apple___Apple_scab": {
                "severity": "High",
                "treatment": "Apply fungicide (captan or mancozeb) every 7-14 days during wet periods. Remove fallen leaves.",
                "prevention": "Plant resistant varieties. Ensure good air circulation. Apply dormant oil in spring.",
                "timeline": {
                    "immediate": "Apply fungicide within 24 hours",
                    "week_1": "Second fungicide application, remove infected leaves",
                    "week_2": "Monitor for new infections, continue spray program",
                    "long_term": "Annual sanitation, resistant variety selection"
                },
                "risk_factors": ["wet_weather", "poor_air_circulation", "susceptible_variety"]
            },
            
            "Apple___Black_rot": {
                "severity": "High",
                "treatment": "Prune infected branches 6 inches below visible cankers. Apply copper fungicide.",
                "prevention": "Annual pruning, remove mummified fruits, improve drainage.",
                "timeline": {
                    "immediate": "Prune infected areas immediately",
                    "week_1": "Apply copper fungicide, sanitize tools",
                    "week_2": "Second fungicide application",
                    "long_term": "Annual sanitation program"
                },
                "risk_factors": ["wounds", "wet_conditions", "poor_sanitation"]
            },
            
            # Tomato diseases
            "Tomato___Early_blight": {
                "severity": "Medium",
                "treatment": "Apply chlorothalonil or copper-based fungicide. Remove lower infected leaves.",
                "prevention": "Crop rotation, mulching, avoid overhead watering.",
                "timeline": {
                    "immediate": "Remove infected leaves, apply fungicide",
                    "week_1": "Second fungicide application, improve air circulation",
                    "week_2": "Monitor progress, continue treatment if needed",
                    "long_term": "3-year crop rotation, resistant varieties"
                },
                "risk_factors": ["high_humidity", "poor_air_circulation", "overhead_watering"]
            },
            
            "Tomato___Late_blight": {
                "severity": "Critical",
                "treatment": "URGENT: Apply systemic fungicide (metalaxyl + mancozeb). Remove severely infected plants.",
                "prevention": "Use certified disease-free seeds. Monitor weather conditions.",
                "timeline": {
                    "immediate": "Apply systemic fungicide within 6 hours",
                    "week_1": "Daily monitoring, remove infected plants, second application",
                    "week_2": "Continue intensive monitoring and treatment",
                    "long_term": "Destroy all plant debris, soil treatment"
                },
                "risk_factors": ["cool_wet_weather", "infected_seed", "nearby_infected_plants"]
            },
            
            "Tomato___Bacterial_spot": {
                "severity": "Medium",
                "treatment": "Apply copper-based bactericide. Remove infected leaves. Avoid working with wet plants.",
                "prevention": "Use disease-free seeds. Practice crop rotation. Avoid overhead irrigation.",
                "timeline": {
                    "immediate": "Apply copper bactericide, remove infected foliage",
                    "week_1": "Second application, improve ventilation",
                    "week_2": "Monitor for new infections",
                    "long_term": "3-year rotation, resistant varieties"
                },
                "risk_factors": ["overhead_irrigation", "high_humidity", "contaminated_tools"]
            },
            
            # Potato diseases
            "Potato___Early_blight": {
                "severity": "Medium",
                "treatment": "Apply fungicide containing chlorothalonil. Remove infected foliage.",
                "prevention": "Use certified seed potatoes. Practice crop rotation.",
                "timeline": {
                    "immediate": "Apply fungicide, remove infected leaves",
                    "week_1": "Second application, hill soil around plants",
                    "week_2": "Continue monitoring and treatment",
                    "long_term": "4-year crop rotation"
                },
                "risk_factors": ["warm_humid_weather", "poor_nutrition", "water_stress"]
            },
            
            "Potato___Late_blight": {
                "severity": "Critical",
                "treatment": "URGENT: Apply systemic fungicide. Destroy infected plants. Harvest healthy tubers immediately.",
                "prevention": "Plant resistant varieties. Monitor weather for blight-favorable conditions.",
                "timeline": {
                    "immediate": "Apply fungicide within 4 hours, destroy infected plants",
                    "week_1": "Harvest uninfected tubers, continue monitoring",
                    "week_2": "Field sanitation, soil treatment",
                    "long_term": "Resistant varieties, weather monitoring system"
                },
                "risk_factors": ["cool_wet_weather", "infected_seed", "poor_drainage"]
            },
            
            # Corn diseases
            "Corn_(maize)___Common_rust_": {
                "severity": "Low",
                "treatment": "Monitor spread. Apply fungicide if infection is severe.",
                "prevention": "Plant resistant hybrids. Maintain field sanitation.",
                "timeline": {
                    "immediate": "Assess infection level",
                    "week_1": "Apply fungicide if >50% plants affected",
                    "week_2": "Monitor progress",
                    "long_term": "Select resistant hybrids for next season"
                },
                "risk_factors": ["high_humidity", "moderate_temperatures", "susceptible_variety"]
            },
            
            # Default for healthy plants
            "healthy": {
                "severity": "None",
                "treatment": "Continue current care practices. Monitor regularly for early signs of stress.",
                "prevention": "Maintain proper nutrition, watering, and spacing. Regular inspection.",
                "timeline": {
                    "immediate": "Continue monitoring",
                    "week_1": "Regular inspection for stress signs",
                    "week_2": "Maintain optimal growing conditions",
                    "long_term": "Preventive care program"
                },
                "risk_factors": []
            }
        }
    
    def _initialize_risk_model(self) -> Dict:
        """Initialize risk assessment model"""
        return {
            "severity_weights": {
                "Critical": 1.0,
                "High": 0.8,
                "Medium": 0.6,
                "Low": 0.4,
                "None": 0.0
            },
            "confidence_threshold": {
                "high": 90,
                "medium": 70,
                "low": 50
            },
            "affected_area_impact": {
                "critical": 50,
                "severe": 30,
                "moderate": 15,
                "mild": 5
            }
        }
    
    def formulate_strategy(self, diagnostic_report: Dict) -> Dict:
        """Formulate comprehensive treatment strategy"""
        self.status = "Analyzing"
        
        # Extract key diagnostic information
        diagnosis = diagnostic_report["diagnosis"]
        confidence = diagnostic_report["confidence"]
        affected_area = diagnostic_report["affected_area_percentage"]
        health_score = diagnostic_report["health_score"]
        disease_severity = diagnostic_report.get("disease_severity", "Unknown")
        
        # Get treatment information
        treatment_info = self._get_treatment_info(diagnosis)
        
        # Perform risk assessment
        risk_assessment = self._assess_comprehensive_risk(
            diagnosis, confidence, affected_area, health_score, disease_severity
        )
        
        # Generate action priorities
        action_priorities = self._generate_action_priorities(
            treatment_info, risk_assessment, affected_area
        )
        
        # Create monitoring plan
        monitoring_plan = self._create_monitoring_plan(diagnosis, risk_assessment)
        
        # Generate economic impact assessment
        economic_impact = self._assess_economic_impact(
            diagnosis, affected_area, risk_assessment["risk_score"]
        )
        
        self.status = "Complete"
        
        return {
            "primary_diagnosis": diagnosis,
            "confidence_level": self._categorize_confidence(confidence),
            "risk_assessment": risk_assessment,
            "treatment_strategy": treatment_info,
            "action_priorities": action_priorities,
            "monitoring_plan": monitoring_plan,
            "economic_impact": economic_impact,
            "success_indicators": self._define_success_indicators(diagnosis),
            "strategy_timestamp": datetime.now().isoformat(),
            "strategy_status": "Success"
        }
    
    def _get_treatment_info(self, diagnosis: str) -> Dict:
        """Get treatment information for diagnosis"""
        # Clean diagnosis string
        clean_diagnosis = diagnosis.replace(": ", "___").replace(" ", "_")
        
        # Check for exact match
        if clean_diagnosis in self.treatment_database:
            return self.treatment_database[clean_diagnosis]
        
        # Check for partial matches
        for key in self.treatment_database.keys():
            if any(word in clean_diagnosis.lower() for word in key.lower().split("___")):
                return self.treatment_database[key]
        
        # Check if healthy
        if "healthy" in diagnosis.lower():
            return self.treatment_database["healthy"]
        
        # Default treatment
        return {
            "severity": "Unknown",
            "treatment": "Consult with local agricultural extension service for specific treatment recommendations.",
            "prevention": "Monitor plant health regularly and maintain good cultural practices.",
            "timeline": {
                "immediate": "Seek professional consultation",
                "week_1": "Implement recommended treatments",
                "week_2": "Monitor response to treatment",
                "long_term": "Follow professional guidance"
            },
            "risk_factors": ["unknown_pathogen"]
        }
    
    def _assess_comprehensive_risk(self, diagnosis: str, confidence: float, 
                                  affected_area: float, health_score: float, 
                                  disease_severity: str) -> Dict:
        """Comprehensive risk assessment"""
        risk_score = 0
        risk_factors = []
        
        # Diagnosis-based risk
        treatment_info = self._get_treatment_info(diagnosis)
        severity = treatment_info["severity"]
        
        if severity == "Critical":
            risk_score += 40
            risk_factors.append("Critical disease detected")
        elif severity == "High":
            risk_score += 30
            risk_factors.append("High severity disease")
        elif severity == "Medium":
            risk_score += 20
            risk_factors.append("Moderate disease severity")
        elif severity == "Low":
            risk_score += 10
            risk_factors.append("Low severity condition")
        
        # Confidence-based risk
        if confidence < 70:
            risk_score += 15
            risk_factors.append("Low diagnostic confidence")
        elif confidence < 85:
            risk_score += 5
            risk_factors.append("Moderate diagnostic confidence")
        
        # Affected area impact
        if affected_area > 50:
            risk_score += 25
            risk_factors.append("Extensive leaf damage")
        elif affected_area > 30:
            risk_score += 15
            risk_factors.append("Significant leaf damage")
        elif affected_area > 15:
            risk_score += 10
            risk_factors.append("Moderate leaf damage")
        
        # Health score impact
        if health_score < 40:
            risk_score += 20
            risk_factors.append("Poor overall plant health")
        elif health_score < 60:
            risk_score += 10
            risk_factors.append("Compromised plant health")
        
        # Determine risk level
        if risk_score >= 80:
            risk_level = "Critical"
            urgency = "Immediate action required"
        elif risk_score >= 60:
            risk_level = "High"
            urgency = "Action required within 24 hours"
        elif risk_score >= 40:
            risk_level = "Medium"
            urgency = "Action required within 48 hours"
        elif risk_score >= 20:
            risk_level = "Low"
            urgency = "Monitor and treat as needed"
        else:
            risk_level = "Minimal"
            urgency = "Continue regular monitoring"
        
        return {
            "risk_level": risk_level,
            "risk_score": min(100, risk_score),
            "urgency": urgency,
            "risk_factors": risk_factors,
            "intervention_window": self._calculate_intervention_window(risk_level)
        }
    
    def _generate_action_priorities(self, treatment_info: Dict, 
                                   risk_assessment: Dict, affected_area: float) -> List[Dict]:
        """Generate prioritized action list"""
        actions = []
        
        # Priority 1: Immediate interventions
        if risk_assessment["risk_level"] in ["Critical", "High"]:
            actions.append({
                "priority": 1,
                "action": "Emergency Treatment",
                "description": treatment_info["treatment"],
                "timeframe": "0-6 hours",
                "critical": True
            })
        
        # Priority 2: Containment measures
        if affected_area > 20:
            actions.append({
                "priority": 2,
                "action": "Containment",
                "description": "Isolate affected plants, sanitize tools, prevent spread",
                "timeframe": "6-24 hours",
                "critical": risk_assessment["risk_level"] == "Critical"
            })
        
        # Priority 3: Treatment application
        actions.append({
            "priority": 3,
            "action": "Treatment Application",
            "description": treatment_info["treatment"],
            "timeframe": treatment_info["timeline"]["immediate"],
            "critical": False
        })
        
        # Priority 4: Environmental management
        actions.append({
            "priority": 4,
            "action": "Environmental Control",
            "description": "Optimize growing conditions, improve air circulation, adjust watering",
            "timeframe": "1-3 days",
            "critical": False
        })
        
        # Priority 5: Prevention measures
        actions.append({
            "priority": 5,
            "action": "Prevention Implementation",
            "description": treatment_info["prevention"],
            "timeframe": "Ongoing",
            "critical": False
        })
        
        return actions
    
    def _create_monitoring_plan(self, diagnosis: str, risk_assessment: Dict) -> Dict:
        """Create detailed monitoring plan"""
        if risk_assessment["risk_level"] == "Critical":
            frequency = "Every 6 hours for first 48 hours, then daily"
            duration = "Until complete recovery (4-8 weeks)"
        elif risk_assessment["risk_level"] == "High":
            frequency = "Daily for first week, then every 2-3 days"
            duration = "Until symptoms resolve (2-6 weeks)"
        elif risk_assessment["risk_level"] == "Medium":
            frequency = "Every 2-3 days for first 2 weeks"
            duration = "Until improvement confirmed (2-4 weeks)"
        else:
            frequency = "Weekly monitoring"
            duration = "1-2 weeks"
        
        return {
            "monitoring_frequency": frequency,
            "monitoring_duration": duration,
            "key_indicators": [
                "New symptom development",
                "Spread to other leaves/plants",
                "Response to treatment",
                "Overall plant vigor"
            ],
            "documentation": "Photo documentation recommended for progress tracking"
        }
    
    def _assess_economic_impact(self, diagnosis: str, affected_area: float, 
                               risk_score: int) -> Dict:
        """Assess economic impact and cost-benefit analysis"""
        # Base impact assessment
        if "healthy" in diagnosis.lower():
            impact_level = "None"
            yield_impact = 0
        elif risk_score >= 80:
            impact_level = "Severe"
            yield_impact = min(80, affected_area * 1.5)
        elif risk_score >= 60:
            impact_level = "Moderate"
            yield_impact = min(60, affected_area * 1.2)
        elif risk_score >= 40:
            impact_level = "Mild"
            yield_impact = min(40, affected_area * 1.0)
        else:
            impact_level = "Minimal"
            yield_impact = min(20, affected_area * 0.5)
        
        return {
            "impact_level": impact_level,
            "estimated_yield_loss": f"{yield_impact:.1f}%",
            "treatment_cost": "Low to Medium" if risk_score < 60 else "Medium to High",
            "cost_benefit": "Treatment recommended" if yield_impact > 10 else "Monitor and assess",
            "long_term_implications": self._assess_long_term_implications(diagnosis, risk_score)
        }
    
    def _define_success_indicators(self, diagnosis: str) -> List[str]:
        """Define success indicators for treatment"""
        base_indicators = [
            "No new symptom development",
            "Existing symptoms stabilize or improve",
            "New growth appears healthy",
            "Overall plant vigor improves"
        ]
        
        if "blight" in diagnosis.lower():
            base_indicators.extend([
                "Lesion expansion stops",
                "No sporulation on affected areas"
            ])
        elif "spot" in diagnosis.lower():
            base_indicators.extend([
                "Spot development ceases",
                "Leaf drop stabilizes"
            ])
        elif "rust" in diagnosis.lower():
            base_indicators.extend([
                "Pustule development stops",
                "Spore production decreases"
            ])
        
        return base_indicators
    
    def _categorize_confidence(self, confidence: float) -> str:
        """Categorize confidence level"""
        if confidence >= 90:
            return "Very High"
        elif confidence >= 80:
            return "High"
        elif confidence >= 70:
            return "Moderate"
        elif confidence >= 60:
            return "Low"
        else:
            return "Very Low"
    
    def _calculate_intervention_window(self, risk_level: str) -> str:
        """Calculate optimal intervention window"""
        windows = {
            "Critical": "0-6 hours",
            "High": "6-24 hours",
            "Medium": "1-3 days",
            "Low": "3-7 days",
            "Minimal": "1-2 weeks"
        }
        return windows.get(risk_level, "As needed")
    
    def _assess_long_term_implications(self, diagnosis: str, risk_score: int) -> str:
        """Assess long-term implications"""
        if risk_score >= 80:
            return "May require replanting or significant crop loss prevention measures"
        elif risk_score >= 60:
            return "Potential for reduced yield and quality if untreated"
        elif risk_score >= 40:
            return "Minor impact on yield with proper treatment"
        else:
            return "Minimal long-term impact expected"
