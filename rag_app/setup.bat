@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo Next steps:
echo 1. Get Google API key from https://ai.google.dev
echo 2. Add your API key to .env file (GOOGLE_API_KEY=your_key)
echo 3. Run: streamlit run app.py
echo.
pause
