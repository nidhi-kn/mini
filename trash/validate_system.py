"""
Comprehensive validation script for Agentic AI Plant Health System
Checks all components, functions, and potential issues
Windows Compatible Version
"""

import sys
import traceback
import numpy as np
import cv2
from datetime import datetime

def test_imports():
    """Test all required imports"""
    print("1. Testing Imports...")
    try:
        import streamlit as st
        import numpy as np
        import cv2
        from PIL import Image
        import io
        from datetime import datetime
        import matplotlib.pyplot as plt
        import matplotlib.cm as cm
        from typing import Dict, Tuple, Optional
        print("   [OK] All imports successful")
        return True
    except Exception as e:
        print(f"   [ERROR] Import failed: {e}")
        return False

def test_agent_classes():
    """Test agent class definitions"""
    print("2. Testing Agent Classes...")
    try:
        from agentic_plant_health_app import ObserverAgent, DiagnosticianAgent, StrategistAgent, AgenticOrchestrator
        
        # Test instantiation
        observer = ObserverAgent()
        diagnostician = DiagnosticianAgent()
        strategist = StrategistAgent()
        orchestrator = AgenticOrchestrator()
        
        print("   [OK] All agent classes instantiated successfully")
        return True
    except Exception as e:
        print(f"   [ERROR] Agent class error: {e}")
        traceback.print_exc()
        return False

def test_observer_agent():
    """Test Observer Agent functionality"""
    print("3. Testing Observer Agent...")
    try:
        from agentic_plant_health_app import ObserverAgent
        
        # Create test image
        test_image = np.zeros((300, 300, 3), dtype=np.uint8)
        test_image[:, :, 1] = 150  # Green channel
        test_image[50:250, 50:250, 1] = 200  # Brighter center
        
        observer = ObserverAgent()
        result = observer.observe_and_preprocess(test_image)
        
        # Validate result structure
        required_keys = ['original_image', 'processed_image', 'leaf_isolated', 'mask', 
                        'leaf_area_percentage', 'dimensions', 'preprocessing_status']
        
        for key in required_keys:
            if key not in result:
                raise ValueError(f"Missing key in result: {key}")
        
        if result['preprocessing_status'] != 'Success':
            raise ValueError("Preprocessing failed")
            
        print(f"   [OK] Observer Agent working - Leaf area: {result['leaf_area_percentage']}%")
        return True
    except Exception as e:
        print(f"   [ERROR] Observer Agent error: {e}")
        traceback.print_exc()
        return False

def test_diagnostician_agent():
    """Test Diagnostician Agent functionality"""
    print("4. Testing Diagnostician Agent...")
    try:
        from agentic_plant_health_app import ObserverAgent, DiagnosticianAgent
        
        # Create test data
        test_image = np.zeros((300, 300, 3), dtype=np.uint8)
        test_image[:, :, 1] = 150
        
        observer = ObserverAgent()
        preprocessed = observer.observe_and_preprocess(test_image)
        
        diagnostician = DiagnosticianAgent()
        result = diagnostician.diagnose_holistically(preprocessed)
        
        # Validate result structure
        required_keys = ['diagnosis', 'confidence', 'affected_area_percentage', 
                        'health_score', 'gradcam_heatmap', 'gradcam_overlay',
                        'analysis_timestamp', 'diagnostic_status']
        
        for key in required_keys:
            if key not in result:
                raise ValueError(f"Missing key in result: {key}")
        
        if result['diagnostic_status'] != 'Success':
            raise ValueError("Diagnosis failed")
            
        print(f"   [OK] Diagnostician Agent working - Diagnosis: {result['diagnosis']}")
        print(f"   [OK] Confidence: {result['confidence']}%, Health Score: {result['health_score']}")
        return True
    except Exception as e:
        print(f"   [ERROR] Diagnostician Agent error: {e}")
        traceback.print_exc()
        return False

def test_strategist_agent():
    """Test Strategist Agent functionality"""
    print("5. Testing Strategist Agent...")
    try:
        from agentic_plant_health_app import ObserverAgent, DiagnosticianAgent, StrategistAgent
        
        # Create test data
        test_image = np.zeros((300, 300, 3), dtype=np.uint8)
        test_image[:, :, 1] = 150
        
        observer = ObserverAgent()
        preprocessed = observer.observe_and_preprocess(test_image)
        
        diagnostician = DiagnosticianAgent()
        diagnosis = diagnostician.diagnose_holistically(preprocessed)
        
        strategist = StrategistAgent()
        result = strategist.formulate_strategy(diagnosis)
        
        # Validate result structure
        required_keys = ['risk_level', 'risk_score', 'actionable_advice', 
                        'prevention_measures', 'treatment_timeline',
                        'strategy_timestamp', 'strategy_status']
        
        for key in required_keys:
            if key not in result:
                raise ValueError(f"Missing key in result: {key}")
        
        if result['strategy_status'] != 'Success':
            raise ValueError("Strategy formulation failed")
            
        print(f"   [OK] Strategist Agent working - Risk Level: {result['risk_level']}")
        return True
    except Exception as e:
        print(f"   [ERROR] Strategist Agent error: {e}")
        traceback.print_exc()
        return False

def test_full_orchestration():
    """Test complete orchestration"""
    print("6. Testing Full Orchestration...")
    try:
        from agentic_plant_health_app import AgenticOrchestrator
        
        # Create test image
        test_image = np.zeros((300, 300, 3), dtype=np.uint8)
        test_image[:, :, 1] = 150
        test_image[50:250, 50:250, 1] = 200
        
        orchestrator = AgenticOrchestrator()
        result = orchestrator.process_plant_image(test_image)
        
        # Validate result structure
        required_keys = ['session_id', 'preprocessing', 'diagnosis', 'strategy', 'agent_status']
        
        for key in required_keys:
            if key not in result:
                raise ValueError(f"Missing key in result: {key}")
        
        # Check agent statuses
        for agent, status in result['agent_status'].items():
            if status != 'Complete':
                raise ValueError(f"Agent {agent} status is {status}, expected Complete")
        
        print(f"   [OK] Full orchestration working - Session ID: {result['session_id']}")
        return True
    except Exception as e:
        print(f"   [ERROR] Orchestration error: {e}")
        traceback.print_exc()
        return False

def test_streamlit_compatibility():
    """Test Streamlit compatibility"""
    print("7. Testing Streamlit Compatibility...")
    try:
        import streamlit as st
        
        # Test if main function can be imported
        from agentic_plant_health_app import main
        
        print("   [OK] Streamlit main function accessible")
        return True
    except Exception as e:
        print(f"   [ERROR] Streamlit compatibility error: {e}")
        return False

def main():
    """Run all validation tests"""
    print("Comprehensive System Validation")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_agent_classes,
        test_observer_agent,
        test_diagnostician_agent,
        test_strategist_agent,
        test_full_orchestration,
        test_streamlit_compatibility
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            print()
        except Exception as e:
            print(f"   [CRITICAL ERROR] {e}")
            print()
    
    print("=" * 50)
    print(f"VALIDATION RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("SUCCESS: All tests passed! System is ready for deployment.")
        print("To run the application:")
        print("  python -m streamlit run agentic_plant_health_app.py")
    else:
        print(f"WARNING: {total - passed} tests failed. Please review errors above.")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
