@echo off
REM Roda o teste de desempenho do modelo (precisa do start_api.bat ter sido executado uma vez)
cd /d "%~dp0"
call venv\Scripts\activate
pytest -v
pause
