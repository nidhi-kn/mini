"""
Coordinator Agent - Facilitates Multi-Agent Collaboration
NOT a controller - coordinates and tracks progress.
Capabilities:
- Monitors agent activities
- Facilitates inter-agent communication
- Tracks overall workflow state
- Intervenes only when agents are stuck
- Aggregates results for UI
"""

from typing import Dict, Any, List
from datetime import datetime
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.base_agent import BaseAgent


class CoordinatorAgent(BaseAgent):
    """
    Coordinator agent that facilitates (not controls) multi-agent workflow.
    Monitors progress and helps agents collaborate effectively.
    """
    
    def __init__(self):
        super().__init__(
            name="CoordinatorAgent",
            capabilities=["workflow_monitoring", "result_aggregation", "agent_facilitation"]
        )
        self.workflow_state = {
            "preprocessing": "pending",
            "diagnosis": "pending",
            "strategy": "pending"
        }
        self.agent_results = {}
        self.start_time = None
        self.workflow_timeout = 60  # seconds
    
    def _setup_subscriptions(self):
        """Subscribe to all major workflow events"""
        # Monitor all agent activities
        self.message_bus.subscribe("image_preprocessed", self._on_preprocessing_complete)
        self.message_bus.subscribe("preprocessing_failed", self._on_preprocessing_failed)
        self.message_bus.subscribe("diagnosis_complete", self._on_diagnosis_complete)
        self.message_bus.subscribe("diagnosis_failed", self._on_diagnosis_failed)
        self.message_bus.subscribe("strategy_complete", self._on_strategy_complete)
        self.message_bus.subscribe("emergency_alert", self._on_emergency_alert)
    
    async def _on_preprocessing_complete(self, message):
        """Track preprocessing completion"""
        self.log("Preprocessing completed successfully", "INFO")
        self.workflow_state["preprocessing"] = "complete"
        self.agent_results["preprocessing"] = message.data
    
    async def _on_preprocessing_failed(self, message):
        """Handle preprocessing failure"""
        self.log("Preprocessing failed", "ERROR")
        self.workflow_state["preprocessing"] = "failed"
        self.agent_results["preprocessing_error"] = message.data
    
    async def _on_diagnosis_complete(self, message):
        """Track diagnosis completion"""
        self.log("Diagnosis completed successfully", "INFO")
        self.workflow_state["diagnosis"] = "complete"
        self.agent_results["diagnosis"] = message.data
    
    async def _on_diagnosis_failed(self, message):
        """Handle diagnosis failure"""
        self.log("Diagnosis failed", "ERROR")
        self.workflow_state["diagnosis"] = "failed"
        self.agent_results["diagnosis_error"] = message.data
    
    async def _on_strategy_complete(self, message):
        """Track strategy completion"""
        self.log("Strategy formulation completed", "INFO")
        self.workflow_state["strategy"] = "complete"
        self.agent_results["strategy"] = message.data
    
    async def _on_emergency_alert(self, message):
        """Handle emergency alerts from agents"""
        self.log(f"EMERGENCY ALERT: {message.data}", "CRITICAL")
        # Coordinator ensures all agents are aware
        await self.publish_event("broadcast_emergency", message.data, priority=10)
    
    def decide_action(self, context: Dict[str, Any]) -> str:
        """
        Coordinator decides if intervention is needed.
        Only intervenes when workflow is stuck.
        """
        elapsed = context.get("elapsed_time", 0)
        
        if elapsed > self.workflow_timeout:
            self.log("Workflow timeout detected. Intervention needed.", "WARN")
            return "timeout_intervention"
        
        # Check for stuck states
        if all(state == "pending" for state in self.workflow_state.values()):
            if elapsed > 10:
                self.log("All agents still pending. Possible deadlock.", "WARN")
                return "check_agent_health"
        
        return "monitor"
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Coordinate multi-agent workflow.
        Does NOT directly call agents - they work autonomously via events.
        """
        self.update_status("Coordinating")
        self.start_time = datetime.now()
        
        image = input_data.get("image")
        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        self.log(f"Starting workflow session: {session_id}", "INFO")
        
        # Initialize agent instances (they'll auto-subscribe to events)
        from agents.observer_agent import ObserverAgent
        from agents.diagnostician_agent import DiagnosticianAgent
        from agents.strategist_agent import StrategistAgent
        
        observer = ObserverAgent()
        diagnostician = DiagnosticianAgent()
        strategist = StrategistAgent()
        
        # Coordinator FACILITATES workflow by triggering first agent
        # Agents then communicate via events
        try:
            self.log("Initiating preprocessing with Observer Agent", "INFO")
            preprocessing_result = await observer.process({"image": image})
            
            # Check if preprocessing succeeded
            if preprocessing_result.get("preprocessing_status") != "Success":
                return self._handle_workflow_failure("preprocessing", preprocessing_result)
            
            self.log("Initiating diagnosis with Diagnostician Agent", "INFO")
            diagnosis_result = await diagnostician.process({"preprocessed_data": preprocessing_result})
            
            # Check diagnosis success
            if diagnosis_result.get("diagnostic_status") != "Success":
                return self._handle_workflow_failure("diagnosis", diagnosis_result)
            
            self.log("Initiating strategy with Strategist Agent", "INFO")
            strategy_result = await strategist.process({"diagnosis_data": diagnosis_result})
            
            # Aggregate all results
            final_result = self._aggregate_results(
                session_id,
                preprocessing_result,
                diagnosis_result,
                strategy_result,
                [observer, diagnostician, strategist]
            )
            
            self.log(f"Workflow completed successfully in {self._get_elapsed_time()}s", "INFO")
            self.update_status("Complete")
            
            return final_result
            
        except Exception as e:
            self.log(f"Workflow error: {e}", "ERROR")
            return self._handle_workflow_failure("system", {"error": str(e)})
    
    def _aggregate_results(
        self,
        session_id: str,
        preprocessing: Dict,
        diagnosis: Dict,
        strategy: Dict,
        agents: List
    ) -> Dict[str, Any]:
        """
        Aggregate results from all agents.
        Coordinator provides unified view for UI.
        """
        return {
            "session_id": session_id,
            "preprocessing": preprocessing,
            "diagnosis": diagnosis,
            "strategy": strategy,
            "agent_status": {
                agent.name: agent.status for agent in agents
            },
            "agent_states": {
                agent.name: agent.get_state_summary() for agent in agents
            },
            "workflow_metadata": {
                "start_time": self.start_time.isoformat() if self.start_time else None,
                "duration_seconds": self._get_elapsed_time(),
                "coordinator_status": self.status
            },
            "system_events": self.message_bus.get_history(limit=20)
        }
    
    def _handle_workflow_failure(self, stage: str, error_data: Dict) -> Dict[str, Any]:
        """Handle workflow failures gracefully"""
        self.log(f"Workflow failed at stage: {stage}", "ERROR")
        self.update_status(f"Failed at {stage}")
        
        return {
            "session_id": datetime.now().strftime("%Y%m%d_%H%M%S"),
            "status": "failed",
            "failed_stage": stage,
            "error_data": error_data,
            "agent_status": {
                "observer": self.workflow_state.get("preprocessing", "unknown"),
                "diagnostician": self.workflow_state.get("diagnosis", "unknown"),
                "strategist": self.workflow_state.get("strategy", "unknown")
            }
        }
    
    def _get_elapsed_time(self) -> float:
        """Get elapsed time since workflow start"""
        if self.start_time:
            return round((datetime.now() - self.start_time).total_seconds(), 2)
        return 0.0
    
    def assess_confidence(self, result: Any) -> float:
        """
        Coordinator assesses overall workflow confidence.
        Based on individual agent confidences.
        """
        agent_confidences = []
        
        if "preprocessing" in self.agent_results:
            agent_confidences.append(self.agent_results["preprocessing"].get("confidence", 0.8))
        
        if "diagnosis" in self.agent_results:
            agent_confidences.append(self.agent_results["diagnosis"].get("agent_confidence", 0.8))
        
        if "strategy" in self.agent_results:
            agent_confidences.append(self.agent_results["strategy"].get("strategy_confidence", 0.8))
        
        if agent_confidences:
            return sum(agent_confidences) / len(agent_confidences)
        return 0.5
    
    def get_workflow_summary(self) -> Dict[str, Any]:
        """Get summary of current workflow state"""
        return {
            "workflow_state": self.workflow_state,
            "elapsed_time": self._get_elapsed_time(),
            "results_available": list(self.agent_results.keys()),
            "coordinator_status": self.status
        }
