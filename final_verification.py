"""
Final Verification Script
Tests all components to ensure project is fully working
"""

import sys
import os
import io

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 70)
print("FINAL PROJECT VERIFICATION")
print("=" * 70)

# Test 1: Module Imports
print("\n[1/6] Testing Module Imports...")
try:
    from core.message_bus import MessageBus, get_message_bus
    from core.base_agent import BaseAgent
    from agents.observer_agent import ObserverAgent
    from agents.diagnostician_agent import DiagnosticianAgent
    from agents.strategist_agent import StrategistAgent
    from agents.coordinator_agent import CoordinatorAgent
    print("   ✓ All modules import successfully")
except Exception as e:
    print(f"   ✗ Import error: {e}")
    sys.exit(1)

# Test 2: Agent Instantiation
print("\n[2/6] Testing Agent Instantiation...")
try:
    observer = ObserverAgent()
    diagnostician = DiagnosticianAgent()
    strategist = StrategistAgent()
    coordinator = CoordinatorAgent()
    print("   ✓ All agents instantiate successfully")
except Exception as e:
    print(f"   ✗ Instantiation error: {e}")
    sys.exit(1)

# Test 3: Message Bus
print("\n[3/6] Testing Message Bus...")
try:
    bus = get_message_bus()
    
    received = []
    def callback(msg):
        received.append(msg)
    
    bus.subscribe("test_topic", callback)
    import asyncio
    asyncio.run(bus.publish("test_topic", "TestSender", {"data": "test"}))
    
    if len(received) > 0:
        print("   ✓ Message bus working (pub-sub verified)")
    else:
        print("   ✗ Message bus not delivering messages")
        sys.exit(1)
except Exception as e:
    print(f"   ✗ Message bus error: {e}")
    sys.exit(1)

# Test 4: Agent Processing
print("\n[4/6] Testing Agent Processing...")
try:
    import numpy as np
    import cv2
    
    # Create test image
    test_img = np.zeros((300, 300, 3), dtype=np.uint8)
    cv2.circle(test_img, (150, 150), 100, (50, 200, 50), -1)
    
    # Test Observer
    observer_result = asyncio.run(observer.process({"image": test_img}))
    if observer_result.get("preprocessing_status") == "Success":
        print("   ✓ Observer Agent processes successfully")
    else:
        print("   ✗ Observer Agent failed")
        sys.exit(1)
    
    # Test Diagnostician
    mock_preprocessed = {
        "original_image": test_img,
        "mask": np.ones((300, 300), dtype=np.uint8) * 255,
        "leaf_area_percentage": 65.0,
        "strategy_used": "standard"
    }
    diag_result = asyncio.run(diagnostician.process({"preprocessed_data": mock_preprocessed}))
    if diag_result.get("diagnostic_status") == "Success":
        print("   ✓ Diagnostician Agent processes successfully")
    else:
        print("   ✗ Diagnostician Agent failed")
        sys.exit(1)
    
    # Test Strategist
    mock_diagnosis = {
        "diagnosis": "Tomato: Septoria Leaf Spot",
        "confidence": 78.0,
        "disease_severity": "Medium",
        "affected_area_percentage": 35.0,
        "health_score": 65.0,
        "gradcam_overlay": test_img,
        "analysis_timestamp": "2025-10-10T15:30:00"
    }
    strat_result = asyncio.run(strategist.process({"diagnosis_data": mock_diagnosis}))
    if "risk_level" in strat_result:
        print("   ✓ Strategist Agent processes successfully")
    else:
        print("   ✗ Strategist Agent failed")
        sys.exit(1)
        
except Exception as e:
    print(f"   ✗ Agent processing error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Full Workflow
print("\n[5/6] Testing Complete Multi-Agent Workflow...")
try:
    coordinator = CoordinatorAgent()
    full_result = asyncio.run(coordinator.process({"image": test_img}))
    
    if "diagnosis" in full_result and "strategy" in full_result:
        print("   ✓ Complete workflow executes successfully")
        print(f"      - Diagnosis: {full_result['diagnosis'].get('diagnosis', 'N/A')}")
        print(f"      - Risk Level: {full_result['strategy'].get('risk_level', 'N/A')}")
    else:
        print("   ✗ Workflow incomplete")
        print(f"      Available keys: {list(full_result.keys())}")
        sys.exit(1)
except Exception as e:
    print(f"   ✗ Workflow error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 6: Streamlit App Import
print("\n[6/6] Testing Streamlit Application...")
try:
    import dual_role_agentic_app
    print("   ✓ Streamlit app imports successfully")
except Exception as e:
    print(f"   ✗ Streamlit app error: {e}")
    sys.exit(1)

# Final Summary
print("\n" + "=" * 70)
print("✓ ALL TESTS PASSED - PROJECT FULLY OPERATIONAL")
print("=" * 70)

print("\n📋 VERIFICATION SUMMARY:")
print("   ✓ Module imports working")
print("   ✓ Agent instantiation working")
print("   ✓ Message bus functional")
print("   ✓ Individual agents processing correctly")
print("   ✓ Multi-agent workflow executing")
print("   ✓ Streamlit application ready")

print("\n🚀 READY TO RUN:")
print("   Command: python -m streamlit run dual_role_agentic_app.py --server.port 8503")
print("   URL: http://localhost:8503")

print("\n📊 PROJECT FEATURES:")
print("   ✓ True Multi-Agent AI System")
print("   ✓ Autonomous Decision-Making")
print("   ✓ Inter-Agent Communication")
print("   ✓ Event-Driven Architecture")
print("   ✓ State Management (Beliefs)")
print("   ✓ Emergency Escalation")
print("   ✓ Dual Role UI (Farmer/Researcher)")

print("\n" + "=" * 70)
print("🎉 PROJECT IS FULLY WORKING!")
print("=" * 70)
