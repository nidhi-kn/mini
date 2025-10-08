"""
Simple Direct Launcher for Agentic AI Plant Health System
Bypasses Streamlit setup and runs directly
"""

import subprocess
import sys
import os

def main():
    print("Starting Agentic AI Plant Health System...")
    print("=" * 50)
    
    # Check if main file exists in current directory
    if not os.path.exists("agentic_plant_health_app.py"):
        # Try to find it in the mini subdirectory
        if os.path.exists("mini/agentic_plant_health_app.py"):
            print("Found application in mini/ directory. Changing to mini/...")
            os.chdir("mini")
        else:
            print("[ERROR] Main application file not found!")
            print("Current directory:", os.getcwd())
            print("Please navigate to the mini/ directory first:")
            print('cd "C:\\Users\\Nidhi K N\\OneDrive\\Desktop\\coding\\mini"')
            print("Then run: python run_simple.py")
            return
    
    # Set environment to skip Streamlit welcome
    env = os.environ.copy()
    env['STREAMLIT_SERVER_HEADLESS'] = 'true'
    env['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    try:
        print("Launching application...")
        print("Open your browser to: http://localhost:8501")
        print("Press Ctrl+C to stop")
        print("-" * 50)
        
        # Run streamlit with environment settings
        cmd = [
            sys.executable, "-m", "streamlit", "run", 
            "agentic_plant_health_app.py",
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
        print("python -m streamlit run agentic_plant_health_app.py")

if __name__ == "__main__":
    main()
