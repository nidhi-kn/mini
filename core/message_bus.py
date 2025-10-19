"""
Message Bus for Inter-Agent Communication
Enables publish-subscribe pattern for true multi-agent architecture
"""

from typing import Dict, List, Callable, Any
from collections import defaultdict
import asyncio
from datetime import datetime
import uuid


class Message:
    """Message object passed between agents"""
    
    def __init__(self, topic: str, sender: str, data: Any, priority: int = 5):
        self.id = str(uuid.uuid4())
        self.topic = topic
        self.sender = sender
        self.data = data
        self.priority = priority
        self.timestamp = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "topic": self.topic,
            "sender": self.sender,
            "data": self.data,
            "priority": self.priority,
            "timestamp": self.timestamp
        }


class MessageBus:
    """
    Central message bus for agent communication.
    Implements publish-subscribe pattern with async support.
    """
    
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = defaultdict(list)
        self.message_history: List[Message] = []
        self.max_history = 100
        
    def subscribe(self, topic: str, callback: Callable):
        """Subscribe to a topic"""
        self.subscribers[topic].append(callback)
        print(f"[MessageBus] Subscribed to topic: {topic}")
    
    def unsubscribe(self, topic: str, callback: Callable):
        """Unsubscribe from a topic"""
        if topic in self.subscribers and callback in self.subscribers[topic]:
            self.subscribers[topic].remove(callback)
    
    async def publish(self, topic: str, sender: str, data: Any, priority: int = 5):
        """Publish message to topic (async)"""
        message = Message(topic, sender, data, priority)
        
        # Store in history
        self.message_history.append(message)
        if len(self.message_history) > self.max_history:
            self.message_history.pop(0)
        
        # Notify all subscribers
        if topic in self.subscribers:
            tasks = []
            for callback in self.subscribers[topic]:
                if asyncio.iscoroutinefunction(callback):
                    tasks.append(callback(message))
                else:
                    # Wrap sync functions
                    tasks.append(asyncio.to_thread(callback, message))
            
            await asyncio.gather(*tasks, return_exceptions=True)
    
    def publish_sync(self, topic: str, sender: str, data: Any, priority: int = 5):
        """Synchronous publish for non-async contexts"""
        message = Message(topic, sender, data, priority)
        
        # Store in history
        self.message_history.append(message)
        if len(self.message_history) > self.max_history:
            self.message_history.pop(0)
        
        # Notify all subscribers synchronously
        if topic in self.subscribers:
            for callback in self.subscribers[topic]:
                try:
                    callback(message)
                except Exception as e:
                    print(f"[MessageBus] Error in subscriber: {e}")
    
    def get_history(self, topic: str = None, limit: int = 10) -> List[Dict]:
        """Get message history"""
        if topic:
            filtered = [m for m in self.message_history if m.topic == topic]
            return [m.to_dict() for m in filtered[-limit:]]
        return [m.to_dict() for m in self.message_history[-limit:]]
    
    def clear_history(self):
        """Clear message history"""
        self.message_history.clear()


# Global message bus instance
_global_bus = None

def get_message_bus() -> MessageBus:
    """Get or create global message bus"""
    global _global_bus
    if _global_bus is None:
        _global_bus = MessageBus()
    return _global_bus
