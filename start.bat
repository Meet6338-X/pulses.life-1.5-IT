@echo off
echo Select startup mode:
echo 1. Normal (backend + frontend)
echo 2. Docker
echo 3. Backend only
echo 4. Frontend only
choice /c 1234 /n /m "Enter choice (1-4): "
if errorlevel 4 goto frontend
if errorlevel 3 goto backend
if errorlevel 2 goto docker
if errorlevel 1 goto normal

:normal
echo Starting backend and frontend...
start cmd /k "python main.py"
start cmd /k "cd frontend && npm start"
echo Both backend and frontend are starting...
goto end

:docker
echo Starting with Docker...
docker-compose up --build
goto end

:backend
echo Starting backend only...
python main.py
goto end

:frontend
echo Starting frontend only...
cd frontend
npm start
goto end

:end
pause