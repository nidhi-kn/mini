@echo off
echo Starting Agentic AI Plant Health System...
echo.
echo Installing dependencies...
python -m pip install -r requirements.txt
echo.
echo Launching Streamlit application...
echo Open your browser to: http://localhost:8501
echo.
python -m streamlit run agentic_plant_health_app.py --server.headless true --browser.gatherUsageStats false
pause
