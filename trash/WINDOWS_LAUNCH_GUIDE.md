# 🌿 Windows Launch Guide - Agentic AI Plant Health System

## ✅ WINDOWS COMPATIBILITY FIXED

**Issue Resolved:** Removed Unix shebang lines and Unicode characters that caused Windows errors.

---

## 🚀 Launch Options (Windows Compatible)

### Option 1: Simple Direct Launch (Recommended)
```cmd
python run_simple.py
```

### Option 2: Windows Batch File
```cmd
run_app.bat
```
*(Double-click the file or run from command prompt)*

### Option 3: Manual Command
```cmd
python -m streamlit run agentic_plant_health_app.py --server.headless true
```

### Option 4: Windows-Safe Quick Start
```cmd
python quick_start_windows.py
```

---

## 🔧 What Was Fixed

1. **Removed Unix Shebang Lines**
   - `#!/usr/bin/env python3` → Removed from all files
   - Now fully Windows compatible

2. **Fixed Unicode Issues**
   - Replaced emoji characters with text equivalents
   - Created `quick_start_windows.py` with no Unicode

3. **Updated Batch File**
   - Uses `python -m pip` instead of `pip`
   - Uses `python -m streamlit` instead of `streamlit`
   - Added headless mode to skip welcome screen

4. **Added Environment Settings**
   - `STREAMLIT_SERVER_HEADLESS=true`
   - `STREAMLIT_BROWSER_GATHER_USAGE_STATS=false`

---

## 📋 Step-by-Step Instructions

1. **Open Command Prompt**
   - Press `Win + R`
   - Type `cmd` and press Enter

2. **Navigate to Project Directory**
   ```cmd
   cd "C:\Users\Nidhi K N\OneDrive\Desktop\coding\mini"
   ```

3. **Choose Launch Method**
   ```cmd
   # Simplest method:
   python run_simple.py
   
   # Or use batch file:
   run_app.bat
   ```

4. **Access Application**
   - Open browser to: `http://localhost:8501`
   - Upload plant leaf images for diagnosis

---

## 🛠️ Troubleshooting

### If you get "python not recognized":
```cmd
# Use full path:
"C:\Program Files\Python312\python.exe" run_simple.py
```

### If Streamlit is not installed:
```cmd
python -m pip install streamlit numpy opencv-python pillow matplotlib
```

### If port 8501 is busy:
```cmd
python -m streamlit run agentic_plant_health_app.py --server.port 8502
```

---

## ✅ Verification

Run this to test everything works:
```cmd
python test_agents.py
```

Expected output:
```
Testing Agentic AI Plant Health System (No Blockchain)
============================================================
1. Testing Observer Agent...
   [OK] Observer Status: Complete
   [OK] Leaf Area: 100.0%

2. Testing Diagnostician Agent...
   [OK] Diagnostician Status: Complete
   [OK] Diagnosis: [Plant Condition]
   [OK] Confidence: [XX]%, Health Score: [XX]/100

3. Testing Strategist Agent...
   [OK] Strategist Status: Complete
   [OK] Risk Level: [Level]

4. Testing Full Orchestration...
   [OK] Session ID: [Timestamp]
   [OK] All Agents Status: {'observer': 'Complete', 'diagnostician': 'Complete', 'strategist': 'Complete'}

All tests passed! System ready for Streamlit deployment.
```

---

## 🎯 Quick Start Summary

**Fastest way to run:**
1. Open Command Prompt
2. Navigate to project folder
3. Run: `python run_simple.py`
4. Open browser to `http://localhost:8501`
5. Upload plant images and get AI diagnosis!

**Your system is now fully Windows compatible and ready to use!**
