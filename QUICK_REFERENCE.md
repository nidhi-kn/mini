# ⚡ Quick Reference Guide

## 🚀 Run the Application

```bash
# Start Streamlit app
python -m streamlit run dual_role_agentic_app.py --server.port 8501

# Open browser to: http://localhost:8501
```

## 🧪 Run Tests

```bash
# Test multi-agent system
python test_multi_agent_system.py
```

## 📁 Project Structure

```
mini/
├── core/                      # Multi-agent infrastructure
│   ├── message_bus.py        # Agent communication
│   └── base_agent.py         # Base agent class
│
├── agents/                    # Autonomous agents
│   ├── observer_agent.py     # Preprocessing
│   ├── diagnostician_agent.py # Diagnosis
│   ├── strategist_agent.py   # Treatment planning
│   └── coordinator_agent.py  # Workflow facilitator
│
├── dual_role_agentic_app.py  # Main UI (Farmer/Researcher)
├── enhanced_strategist.py     # Enhanced strategy logic
└── test_multi_agent_system.py # Tests
```

## 🎯 Key Files

| File | Purpose |
|------|---------|
| `dual_role_agentic_app.py` | Main Streamlit application |
| `core/message_bus.py` | Inter-agent communication |
| `core/base_agent.py` | Base autonomous agent |
| `agents/observer_agent.py` | Image preprocessing agent |
| `agents/diagnostician_agent.py` | Disease diagnosis agent |
| `agents/strategist_agent.py` | Treatment strategy agent |
| `agents/coordinator_agent.py` | Workflow coordinator |
| `test_multi_agent_system.py` | Test suite |

## 📚 Documentation

| Document | Content |
|----------|---------|
| `README.md` | Overview and quick start |
| `MULTI_AGENT_ARCHITECTURE.md` | Detailed architecture |
| `TRANSFORMATION_SUMMARY.md` | What changed and why |
| `QUICK_REFERENCE.md` | This file |

## 🤖 Agent Overview

### Observer Agent
- **Purpose:** Image preprocessing
- **Decides:** Quality assessment, preprocessing strategy
- **Publishes:** `image_preprocessed`
- **Can request:** Better image

### Diagnostician Agent
- **Purpose:** Disease diagnosis
- **Decides:** Diagnosis approach, confidence
- **Publishes:** `diagnosis_complete`
- **Can request:** Re-preprocessing, verification

### Strategist Agent
- **Purpose:** Treatment planning
- **Decides:** Risk level, strategy intensity
- **Publishes:** `strategy_complete`, `emergency_alert`
- **Can request:** Expert validation

### Coordinator Agent
- **Purpose:** Workflow facilitation
- **Does:** Monitors, aggregates, intervenes if stuck
- **Publishes:** `broadcast_emergency`

## 📨 Event Types

| Event | Publisher | Subscribers |
|-------|-----------|-------------|
| `image_preprocessed` | Observer | Diagnostician, Coordinator |
| `diagnosis_complete` | Diagnostician | Strategist, Coordinator |
| `strategy_complete` | Strategist | Coordinator |
| `emergency_alert` | Strategist | Coordinator |
| `request_[AgentName]` | Any agent | Target agent |

## 🔧 Common Tasks

### Add a New Agent

1. Create file: `agents/my_agent.py`
2. Inherit from `BaseAgent`
3. Implement `decide_action()` and `process()`
4. Subscribe to events in `_setup_subscriptions()`
5. Publish your own events

### View Agent Activity

1. Run Streamlit app
2. Choose Farmer role
3. Upload image and analyze
4. Expand "🤖 Agent Activity & Collaboration"

### Debug Agent Decisions

Check console logs:
```
[AgentName] Status: Analyzing → Complete
[11:46:05] [AgentName] [INFO] Decision message here
```

## 🎨 UI Features

### Farmer Role
- Disease detection
- Grad-CAM visualization
- Health scoring
- Treatment timeline
- **Agent activity viewer** ← NEW!

### Researcher Role
- Species identification
- Morphological analysis
- Botanical taxonomy
- Data export

## ⚡ Performance

- **Preprocessing:** ~0.05s per image
- **Diagnosis:** ~0.1s per image
- **Strategy:** ~0.02s
- **Total workflow:** <0.2s

## 🛠️ Dependencies

```bash
pip install streamlit tensorflow opencv-python numpy pillow matplotlib
```

Or:
```bash
pip install -r enhanced_requirements.txt
```

## 🔍 Troubleshooting

### "Module not found" error
```bash
# Make sure you're in the mini/ directory
cd "C:\Users\Nidhi K N\OneDrive\Desktop\coding\mini"
```

### Test fails
```bash
# Check all dependencies installed
pip install -r enhanced_requirements.txt
```

### Streamlit won't start
```bash
# Try different port
python -m streamlit run dual_role_agentic_app.py --server.port 8502
```

## 📊 Test Coverage

Run tests to verify:
- ✅ Individual agent autonomy
- ✅ Inter-agent communication
- ✅ Event-driven workflow
- ✅ State management
- ✅ Emergency escalation
- ✅ End-to-end collaboration

## 🎯 Key Concepts

**Autonomy:** Agents decide independently  
**Communication:** Message bus, not function calls  
**Events:** Publish-subscribe pattern  
**State:** Agents maintain beliefs  
**Collaboration:** Agents help each other  

## 📖 Learn More

- See `MULTI_AGENT_ARCHITECTURE.md` for architecture details
- See `README.md` for full documentation
- See `TRANSFORMATION_SUMMARY.md` for what changed

---

**Quick Start: Run the app and enjoy autonomous AI agents!** 🚀
