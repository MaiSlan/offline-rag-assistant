@echo off
echo =========================================
echo Starting Local Personal Document Assistant
echo =========================================

:: Activate the virtual environment
call venv\Scripts\activate

:: Run the Streamlit UI
echo Launching Streamlit App...
streamlit run src/app.py

pause