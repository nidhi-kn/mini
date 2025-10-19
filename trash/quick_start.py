"""
Quick Start Script for Agentic AI Plant Health System
Provides multiple ways to launch the application
Windows Compatible Version
"""

import subprocess
import sys
import os
import webbrowser
import time

def check_dependencies():
    """Check if all required packages are installed"""
    print("Checking dependencies...")
    try:
        import streamlit
        import numpy
        import cv2
        import PIL
        import matplotlib
        print("[OK] All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Installing dependencies...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ Dependencies installed successfully")
            return True
        except Exception as install_error:
            print(f"❌ Failed to install dependencies: {install_error}")
            return False

def launch_streamlit():
    """Launch the Streamlit application"""
    print("🚀 Launching Agentic AI Plant Health System...")
    
    try:
        # Try to launch streamlit
        cmd = [sys.executable, "-m", "streamlit", "run", "agentic_plant_health_app.py", "--server.port", "8501"]
        print(f"Running: {' '.join(cmd)}")
        
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a moment for startup
        time.sleep(3)
        
        if process.poll() is None:  # Process is still running
            print("✅ Application launched successfully!")
            print("🌐 Opening browser...")
            try:
                webbrowser.open("http://localhost:8501")
            except:
                print("Could not open browser automatically")
            
            print("\n" + "="*60)
            print("🌿 AGENTIC AI PLANT HEALTH SYSTEM RUNNING")
            print("="*60)
            print("📱 Access the application at: http://localhost:8501")
            print("🔬 Upload a plant leaf image to start diagnosis")
            print("🤖 3 AI agents will analyze your plant's health")
            print("💡 Get actionable treatment recommendations")
            print("\n⚠️  Press Ctrl+C to stop the application")
            print("="*60)
            
            # Keep the process running
            try:
                process.wait()
            except KeyboardInterrupt:
                print("\n🛑 Stopping application...")
                process.terminate()
                print("✅ Application stopped successfully")
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Application failed to start")
            if stderr:
                print(f"Error: {stderr}")
            if stdout:
                print(f"Output: {stdout}")
                
    except Exception as e:
        print(f"❌ Launch error: {e}")
        print("\n💡 Manual launch instructions:")
        print("1. Open terminal/command prompt")
        print("2. Navigate to this directory")
        print("3. Run: python -m streamlit run agentic_plant_health_app.py")
        print("4. Open browser to http://localhost:8501")

def main():
    """Main function"""
    print("Agentic AI Plant Health System - Quick Start")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("agentic_plant_health_app.py"):
        print("❌ Error: agentic_plant_health_app.py not found in current directory")
        print("Please run this script from the project directory")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Cannot proceed without required dependencies")
        return
    
    # Launch application
    launch_streamlit()

if __name__ == "__main__":
    main()
