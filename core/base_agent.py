"""
Base Agent Class
Provides foundation for autonomous agents with:
- State management (beliefs)
- Inter-agent communication
- Decision-making capabilities
- Event-driven behavior
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import asyncio
from abc import ABC, abstractmethod
from .message_bus import get_message_bus, Message


class AgentState:
    """Agent's internal state and beliefs"""
    
    def __init__(self):
        self.beliefs: Dict[str, Any] = {}
        self.goals: List[str] = []
        self.current_task: Optional[str] = None
        self.confidence: float = 1.0
        self.last_action: Optional[str] = None
        self.action_history: List[Dict] = []
    
    def update_belief(self, key: str, value: Any):
        """Update agent's belief about the world"""
        self.beliefs[key] = value
    
    def add_goal(self, goal: str):
        """Add a goal to pursue"""
        if goal not in self.goals:
            self.goals.append(goal)
    
    def complete_goal(self, goal: str):
        """Mark goal as completed"""
        if goal in self.goals:
            self.goals.remove(goal)
    
    def record_action(self, action: str, result: Any):
        """Record action in history"""
        self.action_history.append({
            "action": action,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
        self.last_action = action


class BaseAgent(ABC):
    """
    Base class for all autonomous agents.
    Agents can:
    - Make autonomous decisions
    - Communicate with other agents
    - Maintain internal state (beliefs)
    - React to events
    - Request assistance
    """
    
    def __init__(self, name: str, capabilities: List[str] = None):
        self.name = name
        self.agent_id = f"{name}_{id(self)}"
        self.capabilities = capabilities or []
        self.state = AgentState()
        self.status = "Initialized"
        self.message_bus = get_message_bus()
        
        # Subscribe to relevant topics
        self._setup_subscriptions()
    
    def _setup_subscriptions(self):
        """Override to subscribe to topics"""
        pass
    
    @abstractmethod
    async def process(self, input_data: Any) -> Any:
        """Main processing method - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def decide_action(self, context: Dict[str, Any]) -> str:
        """
        Agent autonomously decides what action to take.
        Returns: action name
        """
        pass
    
    async def publish_event(self, topic: str, data: Any, priority: int = 5):
        """Publish event to message bus"""
        await self.message_bus.publish(topic, self.name, data, priority)
    
    def publish_event_sync(self, topic: str, data: Any, priority: int = 5):
        """Synchronous event publishing"""
        self.message_bus.publish_sync(topic, self.name, data, priority)
    
    async def request_assistance(self, target_agent: str, request: str, data: Any = None) -> Any:
        """
        Request help from another agent.
        Returns response from the target agent.
        """
        request_id = f"req_{datetime.now().timestamp()}"
        request_data = {
            "request_id": request_id,
            "requester": self.name,
            "target": target_agent,
            "request": request,
            "data": data
        }
        
        await self.publish_event(f"request_{target_agent}", request_data, priority=8)
        
        # In a real system, would wait for response
        # For now, log the request
        print(f"[{self.name}] Requested assistance from {target_agent}: {request}")
        return None
    
    def update_status(self, status: str):
        """Update agent status"""
        old_status = self.status
        self.status = status
        print(f"[{self.name}] Status: {old_status} → {status}")
    
    def log(self, message: str, level: str = "INFO"):
        """Agent logging"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [{self.name}] [{level}] {message}")
    
    def can_handle(self, task: str) -> bool:
        """Check if agent can handle a task"""
        return task in self.capabilities
    
    def assess_confidence(self, result: Any) -> float:
        """
        Assess confidence in a result.
        Agents can decide to request help if confidence is low.
        """
        # Override in subclass for specific logic
        return 0.8
    
    def should_request_help(self, confidence: float, threshold: float = 0.7) -> bool:
        """Decide if agent should request help"""
        return confidence < threshold
    
    def get_state_summary(self) -> Dict[str, Any]:
        """Get summary of agent's current state"""
        return {
            "name": self.name,
            "status": self.status,
            "beliefs": self.state.beliefs,
            "goals": self.state.goals,
            "current_task": self.state.current_task,
            "confidence": self.state.confidence,
            "last_action": self.state.last_action
        }
