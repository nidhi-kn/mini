# 🤖 True Multi-Agent AI Architecture

## Overview

This project implements a **true agentic AI ecosystem** with autonomous agents that communicate, collaborate, and make independent decisions. This is NOT a simple pipeline - it's a genuine multi-agent system with:

✅ **Autonomous agents** with their own goals and decision logic  
✅ **Message-passing system** for inter-agent communication  
✅ **Event-driven architecture** - agents react to events  
✅ **Agent beliefs and state management**  
✅ **Modular design** - each agent in separate file  
✅ **Asynchronous processing** capability  
✅ **Collaboration and negotiation** - agents can request help  

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     MESSAGE BUS                             │
│              (Publish-Subscribe Pattern)                     │
└─────────────────────────────────────────────────────────────┘
         ▲              ▲              ▲              ▲
         │              │              │              │
    ┌────┴────┐    ┌───┴────┐    ┌───┴────┐    ┌───┴────┐
    │Observer │    │Diagnos-│    │Strate- │    │Coordi- │
    │ Agent   │    │tician  │    │gist    │    │nator   │
    │         │    │Agent   │    │Agent   │    │Agent   │
    └────┬────┘    └───┬────┘    └───┬────┘    └───┬────┘
         │              │              │              │
         │  Publishes   │  Publishes   │  Publishes   │
         │  Events      │  Events      │  Events      │
         └──────────────┴──────────────┴──────────────┘
                  Autonomous Agents
             (Make independent decisions)
```

---

## Directory Structure

```
mini/
├── core/                          # Core multi-agent infrastructure
│   ├── __init__.py
│   ├── message_bus.py            # Inter-agent communication
│   └── base_agent.py             # Base agent with autonomy
│
├── agents/                        # Autonomous agent modules
│   ├── __init__.py
│   ├── observer_agent.py         # Image preprocessing agent
│   ├── diagnostician_agent.py    # Disease diagnosis agent
│   ├── strategist_agent.py       # Treatment strategy agent
│   └── coordinator_agent.py      # Workflow facilitator
│
├── dual_role_agentic_app.py      # Streamlit UI (farmer/researcher)
├── enhanced_strategist.py         # Enhanced strategy logic
└── test_multi_agent_system.py    # Test suite
```

---

## Core Components

### 1. Message Bus (`core/message_bus.py`)

**Purpose:** Central communication hub for all agents.

**Key Features:**
- Publish-subscribe pattern
- Async message delivery
- Message history tracking
- Priority-based messaging

**Example Usage:**
```python
from core.message_bus import get_message_bus

message_bus = get_message_bus()

# Subscribe to events
message_bus.subscribe("image_preprocessed", callback_function)

# Publish events
await message_bus.publish(
    topic="diagnosis_complete",
    sender="DiagnosticianAgent",
    data={"diagnosis": "Healthy", "confidence": 95.0},
    priority=7
)
```

---

### 2. Base Agent (`core/base_agent.py`)

**Purpose:** Foundation for all autonomous agents.

**Key Features:**
- **State Management:** Agents maintain beliefs about the world
- **Decision Making:** `decide_action()` method for autonomous choices
- **Inter-Agent Communication:** Publish events and request assistance
- **Confidence Assessment:** Agents evaluate their own results
- **Help Requests:** Agents can ask others for help

**Agent Lifecycle:**
```python
class MyAgent(BaseAgent):
    def decide_action(self, context):
        # Agent autonomously decides what to do
        if context["quality"] < 0.5:
            return "request_help"
        return "proceed"
    
    async def process(self, input_data):
        # Main processing with autonomous decisions
        action = self.decide_action(context)
        if action == "request_help":
            await self.request_assistance("OtherAgent", "verify_data")
        return result
```

---

## Agents

### Observer Agent (`agents/observer_agent.py`)

**Responsibilities:**
- Image quality assessment
- Adaptive preprocessing strategy selection
- Leaf isolation and masking

**Autonomous Behaviors:**
1. **Quality Assessment:** Analyzes image and decides if it's good enough
2. **Strategy Selection:** Chooses between standard/enhanced preprocessing
3. **Help Requests:** Requests better image if quality too low
4. **Confidence Evaluation:** Assesses preprocessing success

**Decision Logic:**
```
Image → Quality Assessment → Decision
   ↓
Quality < 30%  → Request better image
Quality < 60%  → Use enhanced preprocessing
Quality >= 60% → Use standard preprocessing
```

**Key Methods:**
- `decide_action()` - Autonomous preprocessing strategy decision
- `_assess_image_quality()` - Image quality scoring
- `process()` - Main preprocessing with decisions

---

### Diagnostician Agent (`agents/diagnostician_agent.py`)

**Responsibilities:**
- Disease classification
- Grad-CAM visualization generation
- Health metrics computation

**Autonomous Behaviors:**
1. **Approach Selection:** Chooses diagnosis strategy based on leaf area
2. **Confidence Assessment:** Evaluates diagnosis reliability
3. **Second Opinion:** Requests help if confidence < threshold
4. **Retry Logic:** Can request re-preprocessing if needed

**Decision Logic:**
```
Leaf Area → Approach Decision → Diagnosis
   ↓
< 5%   → Abort (insufficient data)
< 15%  → Conservative diagnosis
> 15%  → Standard/Advanced diagnosis
   ↓
Confidence < 70% → Request second opinion
```

**Key Methods:**
- `decide_action()` - Diagnosis approach selection
- `assess_confidence()` - Self-evaluation
- `_on_image_preprocessed()` - React to preprocessing events

---

### Strategist Agent (`agents/strategist_agent.py`)

**Responsibilities:**
- Risk assessment
- Treatment plan formulation
- Economic impact analysis

**Autonomous Behaviors:**
1. **Risk Calculation:** Combines severity, area, confidence into risk score
2. **Strategy Selection:** Emergency/Aggressive/Standard/Preventive
3. **Emergency Escalation:** Autonomously escalates critical cases
4. **Validation Requests:** Requests expert review if uncertain

**Decision Logic:**
```
Risk Score Calculation:
  = Severity Score + Area Score + Confidence Penalty
   ↓
>= 80 → Emergency Strategy + Escalation
>= 60 → Aggressive Strategy
>= 30 → Standard Strategy
< 30  → Preventive Strategy
```

**Key Methods:**
- `_calculate_risk_score()` - Autonomous risk assessment
- `_apply_emergency_modifications()` - Emergency protocol
- `_on_diagnosis_complete()` - React to diagnosis events

---

### Coordinator Agent (`agents/coordinator_agent.py`)

**Responsibilities:**
- Workflow facilitation (NOT control)
- Progress monitoring
- Result aggregation

**Autonomous Behaviors:**
1. **Monitoring:** Tracks agent progress via events
2. **Intervention:** Only acts if workflow stuck/timeout
3. **Event Broadcasting:** Relays critical messages
4. **State Aggregation:** Collects results for UI

**Important:** Coordinator **facilitates** workflow, doesn't **control** it.

**Workflow Pattern:**
```
Coordinator initiates first agent
   ↓
Agents communicate via events
   ↓
Coordinator monitors progress
   ↓
Intervenes only if stuck/timeout
   ↓
Aggregates final results
```

---

## Event-Driven Workflow

### Message Flow Example:

```
1. Coordinator → Observer.process(image)
2. Observer publishes: "image_preprocessed" event
3. Diagnostician subscribes to event → receives data
4. Diagnostician processes → publishes "diagnosis_complete"
5. Strategist subscribes → receives diagnosis
6. Strategist processes → publishes "strategy_complete"
7. Coordinator aggregates all results
```

### Inter-Agent Communication:

Agents can communicate without coordinator:
```python
# Diagnostician requests help from Observer
await self.request_assistance(
    target_agent="ObserverAgent",
    request="reprocess_with_enhanced",
    data=preprocessed_data
)

# Observer subscribed to its request topic
# Receives message and decides how to respond
```

---

## Agent State & Beliefs

Each agent maintains internal state:

```python
agent.state = {
    "beliefs": {
        "image_quality": 0.85,
        "preprocessing_reliable": True
    },
    "goals": ["preprocess_image", "verify_quality"],
    "confidence": 0.9,
    "last_action": "enhanced_preprocessing"
}
```

Agents update beliefs as they learn:
```python
self.state.update_belief("image_quality", 0.85)
self.state.record_action("preprocess", result)
```

---

## Async Processing

Agents use async/await for non-blocking operations:

```python
async def process(self, input_data):
    # Non-blocking processing
    result = await self.some_async_operation()
    
    # Publish events asynchronously
    await self.publish_event("task_complete", result)
    
    return result
```

In Streamlit (sync context):
```python
import asyncio
coordinator = CoordinatorAgent()
results = asyncio.run(coordinator.process({"image": image}))
```

---

## Key Differences: Pipeline vs Multi-Agent

### ❌ Old Pipeline (Pseudo-Agentic):
```python
# Direct sequential calls
preprocessed = observer.observe(image)
diagnosis = diagnostician.diagnose(preprocessed)
strategy = strategist.formulate(diagnosis)
```
- No autonomy
- Direct function calls
- No communication
- No decision-making

### ✅ New Multi-Agent (True Agentic):
```python
# Event-driven collaboration
observer.process(image)  # Publishes "image_preprocessed"
  ↓ (event bus)
diagnostician hears event → processes autonomously
  ↓ (event bus)
strategist hears event → processes autonomously
```
- Full autonomy
- Message passing
- Event-driven
- Independent decisions
- Can request help
- State management

---

## Testing

Run the test suite:
```bash
python test_multi_agent_system.py
```

Tests verify:
- ✅ Individual agent autonomy
- ✅ Inter-agent communication
- ✅ Event-driven workflow
- ✅ State management
- ✅ Help requests
- ✅ End-to-end multi-agent collaboration

---

## Running the System

### Option 1: Streamlit UI (Recommended)
```bash
python -m streamlit run dual_role_agentic_app.py --server.port 8501
```

### Option 2: Programmatic Use
```python
import asyncio
from agents.coordinator_agent import CoordinatorAgent

async def analyze_plant(image):
    coordinator = CoordinatorAgent()
    results = await coordinator.process({"image": image})
    return results

# Run
results = asyncio.run(analyze_plant(my_image))
```

---

## Viewing Agent Activity

In the Streamlit UI, expand **"🤖 Agent Activity & Collaboration"** to see:
- Agent states and beliefs
- Inter-agent messages
- Workflow performance
- Autonomous decisions

---

## Extending the System

### Adding a New Agent:

1. **Create agent file:** `agents/my_new_agent.py`
```python
from core.base_agent import BaseAgent

class MyNewAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="MyNewAgent",
            capabilities=["capability1", "capability2"]
        )
    
    def _setup_subscriptions(self):
        # Subscribe to relevant topics
        self.message_bus.subscribe("some_event", self._handle_event)
    
    def decide_action(self, context):
        # Autonomous decision logic
        if context["condition"]:
            return "action_a"
        return "action_b"
    
    async def process(self, input_data):
        # Main processing
        action = self.decide_action(context)
        result = self._execute_action(action)
        await self.publish_event("my_event", result)
        return result
```

2. **Add to agents/__init__.py**
3. **Subscribe to events from other agents**
4. **Publish events for downstream agents**

---

## Benefits of This Architecture

✅ **Scalability:** Easy to add new agents  
✅ **Maintainability:** Modular, separated concerns  
✅ **Testability:** Test agents independently  
✅ **Flexibility:** Agents can be swapped/upgraded  
✅ **Transparency:** Full visibility into agent decisions  
✅ **Robustness:** Agents can handle failures autonomously  
✅ **True AI:** Genuine autonomous behavior  

---

## Summary

You now have a **TRUE multi-agent AI system** where:
- Agents make autonomous decisions
- Agents communicate via message bus
- Agents maintain beliefs and state
- Agents can request help from each other
- Workflow is event-driven, not procedural
- Coordinator facilitates, doesn't control

This is the foundation for building complex, intelligent, collaborative AI systems! 🎉
