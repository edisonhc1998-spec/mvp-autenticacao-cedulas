@echo off
REM Sobe a API. Na primeira vez, cria o ambiente virtual e instala as dependências.
cd /d "%~dp0"

if not exist venv (
    echo Criando ambiente virtual...
    py -3.13 -m venv venv 2>nul || python -m venv venv
    call venv\Scripts\activate
    echo Instalando dependencias...
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate
)

python app.py
pause
