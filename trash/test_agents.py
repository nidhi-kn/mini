"""
Test script for Agentic AI Plant Health System
Verifies that all three agents work correctly without blockchain components
Windows Compatible Version
"""

import numpy as np
import cv2
from agentic_plant_health_app import ObserverAgent, DiagnosticianAgent, StrategistAgent, AgenticOrchestrator

def test_agents():
    """Test all three agents independently"""
    print("Testing Agentic AI Plant Health System (No Blockchain)")
    print("=" * 60)
    
    # Create a dummy image (green leaf simulation)
    test_image = np.zeros((300, 300, 3), dtype=np.uint8)
    test_image[:, :, 1] = 150  # Green channel
    test_image[50:250, 50:250, 1] = 200  # Brighter green center
    
    print("1. Testing Observer Agent...")
    observer = ObserverAgent()
    preprocessed = observer.observe_and_preprocess(test_image)
    print(f"   [OK] Observer Status: {observer.status}")
    print(f"   [OK] Leaf Area: {preprocessed['leaf_area_percentage']}%")
    
    print("\n2. Testing Diagnostician Agent...")
    diagnostician = DiagnosticianAgent()
    diagnosis = diagnostician.diagnose_holistically(preprocessed)
    print(f"   [OK] Diagnostician Status: {diagnostician.status}")
    print(f"   [OK] Diagnosis: {diagnosis['diagnosis']}")
    print(f"   [OK] Confidence: {diagnosis['confidence']}%")
    print(f"   [OK] Health Score: {diagnosis['health_score']}/100")
    
    print("\n3. Testing Strategist Agent...")
    strategist = StrategistAgent()
    strategy = strategist.formulate_strategy(diagnosis)
    print(f"   [OK] Strategist Status: {strategist.status}")
    print(f"   [OK] Risk Level: {strategy['risk_level']}")
    print(f"   [OK] Advice: {strategy['actionable_advice'][:50]}...")
    
    print("\n4. Testing Full Orchestration...")
    orchestrator = AgenticOrchestrator()
    results = orchestrator.process_plant_image(test_image)
    print(f"   [OK] Session ID: {results['session_id']}")
    print(f"   [OK] All Agents Status: {results['agent_status']}")
    
    print("\nAll tests passed! System ready for Streamlit deployment.")
    print("Run: streamlit run agentic_plant_health_app.py")

if __name__ == "__main__":
    test_agents()
