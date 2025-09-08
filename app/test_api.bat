@echo off
SETLOCAL ENABLEDELAYEDEXPANSION

REM --- Configuración de usuario ---
SET USERNAME=prueba4
SET PASSWORD=123456

REM --- Registro de usuario ---
echo === Registro de usuario ===
curl -s -X POST "http://127.0.0.1:8000/auth/register" ^
     -H "Content-Type: application/json" ^
     -d "{\"username\":\"%USERNAME%\",\"password\":\"%PASSWORD%\"}"
echo.
echo.

REM --- Login de usuario ---
echo === Login de usuario ===
for /f "tokens=*" %%i in ('curl -s -X POST "http://127.0.0.1:8000/auth/login" ^
     -H "Content-Type: application/x-www-form-urlencoded" ^
     -d "username=%USERNAME%&password=%PASSWORD%"') do set LOGIN_RESPONSE=%%i

echo Respuesta login:
echo %LOGIN_RESPONSE%
echo.

REM --- Extraer token correctamente ---
for /f "tokens=2 delims=:" %%a in ('echo %LOGIN_RESPONSE% ^| findstr "access_token"') do (
    set RAW_TOKEN=%%~a
)

REM Eliminar comillas, espacios, llaves y saltos de línea
set RAW_TOKEN=%RAW_TOKEN:"=%
set RAW_TOKEN=%RAW_TOKEN:}=%
set RAW_TOKEN=%RAW_TOKEN: =%
set TOKEN=%RAW_TOKEN%

REM --- Crear tarea usando token ---
echo === Crear tarea ===
curl -s -X POST "http://127.0.0.1:8000/tasks/" ^
     -H "Authorization: Bearer %TOKEN%" ^
     -H "Content-Type: application/json" ^
     -d "{\"title\":\"Mi primera tarea\",\"description\":\"Descripción de prueba\"}"
echo.
echo.

REM --- Listar tareas ---
echo === Listar tareas ===
curl -s -X GET "http://127.0.0.1:8000/tasks/" ^
     -H "Authorization: Bearer %TOKEN%"
echo.
echo.

REM --- Actualizar tarea ---  
echo === Actualizar tarea ===
echo === Nota: usa id 1 por defecto, si este no es el id va a decir que no la encontró ===
curl -s -X PUT "http://127.0.0.1:8000/tasks/1" ^
     -H "Authorization: Bearer %TOKEN%" ^
     -H "Content-Type: application/json" ^
     -d "{\"title\":\"Tarea actualizada\",\"description\":\"Descripción actualizada\"}"
echo.
echo.

REM --- Obtener tarea por ID ---
echo === Obtener tarea por ID ===
echo === Nota: usa id 1 por defecto, si este no es el id va a decir que no la encontró ===
curl -s -X GET "http://127.0.0.1:8000/tasks/1" ^
     -H "Authorization: Bearer %TOKEN%"
echo.
echo.

REM --- Eliminar tarea ---
echo === Eliminar tarea ===
echo === Nota: usa id 1 por defecto, si este no es el id va a decir que no la encontró ===
curl -s -X DELETE "http://127.0.0.1:8000/tasks/1" ^
     -H "Authorization: Bearer %TOKEN%"
echo.
echo.

REM --- Listar tareas final ---
echo === Listar tareas final ===
curl -s -X GET "http://127.0.0.1:8000/tasks/" ^
     -H "Authorization: Bearer %TOKEN%"
echo.


pause
