"""
Simple launcher for the Agentic AI Plant Health System
This bypasses Streamlit setup issues and runs the app directly
Windows Compatible Version
"""

import subprocess
import sys
import os

def launch_app():
    """Launch the Streamlit application"""
    print("🚀 Launching Agentic AI Plant Health System...")
    print("=" * 50)
    
    try:
        # Try different ways to run streamlit
        commands = [
            [sys.executable, "-m", "streamlit", "run", "agentic_plant_health_app.py", "--server.port", "8501"],
            ["streamlit", "run", "agentic_plant_health_app.py", "--server.port", "8501"],
            [sys.executable, "-c", "import streamlit.cli; streamlit.cli.main(['run', 'agentic_plant_health_app.py', '--server.port', '8501'])"]
        ]
        
        for i, cmd in enumerate(commands, 1):
            print(f"Attempt {i}: {' '.join(cmd)}")
            try:
                process = subprocess.Popen(
                    cmd,
                    cwd=os.getcwd(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                
                # Wait a moment to see if it starts successfully
                try:
                    stdout, stderr = process.communicate(timeout=3)
                    if process.returncode == 0:
                        print("✅ Application launched successfully!")
                        return
                    else:
                        print(f"❌ Failed with return code {process.returncode}")
                        if stderr:
                            print(f"Error: {stderr}")
                except subprocess.TimeoutExpired:
                    print("✅ Application appears to be running!")
                    print("🌐 Open your browser and go to: http://localhost:8501")
                    print("📱 The Agentic AI Plant Health System should be accessible!")
                    return
                    
            except FileNotFoundError:
                print(f"❌ Command not found: {cmd[0]}")
                continue
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
        
        print("❌ All launch attempts failed.")
        print("💡 Manual instructions:")
        print("1. Open terminal/command prompt")
        print("2. Navigate to this directory")
        print("3. Run: python -m streamlit run agentic_plant_health_app.py")
        print("4. Open browser to http://localhost:8501")
        
    except Exception as e:
        print(f"❌ Launcher error: {e}")

if __name__ == "__main__":
    launch_app()
