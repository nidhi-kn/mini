"""
Launcher for Dual Role Agentic AI Plant System
==============================================
Simple launcher for the farmer/researcher interface system
"""

import subprocess
import sys
import os

def main():
    print("Dual Role Agentic AI Plant System Launcher")
    print("=" * 50)
    
    # Check if main file exists
    if not os.path.exists("dual_role_agentic_app.py"):
        print("[ERROR] dual_role_agentic_app.py not found!")
        print("Please ensure you're in the correct directory.")
        return
    
    # Set environment variables for better Streamlit experience
    env = os.environ.copy()
    env['STREAMLIT_SERVER_HEADLESS'] = 'true'
    env['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    try:
        print("Launching Dual Role Plant System...")
        print("Features:")
        print("- Farmer Role: Plant health diagnosis")
        print("- Researcher Role: Species identification")
        print("\nOpen your browser to: http://localhost:8501")
        print("Press Ctrl+C to stop")
        print("-" * 50)
        
        # Launch the dual role application
        cmd = [
            sys.executable, "-m", "streamlit", "run", 
            "dual_role_agentic_app.py",
            "--server.port", "8501",
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false"
        ]
        
        subprocess.run(cmd, env=env)
        
    except KeyboardInterrupt:
        print("\n[OK] Application stopped")
    except Exception as e:
        print(f"[ERROR] {e}")
        print("\nTry running manually:")
        print("python -m streamlit run dual_role_agentic_app.py")

if __name__ == "__main__":
    main()
