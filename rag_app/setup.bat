@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo Next steps:
echo 1. Install Ollama from https://ollama.ai
echo 2. Run: ollama serve
echo 3. In another terminal, run: streamlit run app.py
echo.
pause
