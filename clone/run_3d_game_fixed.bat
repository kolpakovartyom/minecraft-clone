@echo off
chcp 65001 >nul
echo ========================================
echo MINECRAFT CLONE 3D - ИСПРАВЛЕННАЯ ВЕРСИЯ
echo ========================================
echo.

REM Поиск Python
echo Поиск Python...
set PYTHON_PATH=

REM Проверяем стандартные пути
if exist "C:\Python313\python.exe" (
    set PYTHON_PATH=C:\Python313\python.exe
    echo Найден Python в C:\Python313\
) else if exist "C:\Python312\python.exe" (
    set PYTHON_PATH=C:\Python312\python.exe
    echo Найден Python в C:\Python312\
) else if exist "C:\Python311\python.exe" (
    set PYTHON_PATH=C:\Python311\python.exe
    echo Найден Python в C:\Python311\
) else if exist "C:\Python310\python.exe" (
    set PYTHON_PATH=C:\Python310\python.exe
    echo Найден Python в C:\Python310\
) else if exist "C:\Python39\python.exe" (
    set PYTHON_PATH=C:\Python39\python.exe
    echo Найден Python в C:\Python39\
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python313\python.exe" (
    set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python313\python.exe
    echo Найден Python в AppData\Local\Programs\Python\Python313\
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe" (
    set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe
    echo Найден Python в AppData\Local\Programs\Python\Python312\
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe" (
    set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe
    echo Найден Python в AppData\Local\Programs\Python\Python311\
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe" (
    set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe
    echo Найден Python в AppData\Local\Programs\Python\Python310\
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe" (
    set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe
    echo Найден Python в AppData\Local\Programs\Python\Python39\
)

REM Если не найден, пробуем через PATH
if "%PYTHON_PATH%"=="" (
    echo Поиск Python через PATH...
    python --version >nul 2>&1
    if %errorlevel%==0 (
        set PYTHON_PATH=python
        echo Найден Python через PATH
    ) else (
        echo ОШИБКА: Python не найден!
        echo Установите Python с https://python.org
        pause
        exit /b 1
    )
)

echo.
echo ========================================
echo УСТАНОВКА ЗАВИСИМОСТЕЙ
echo ========================================
echo.

REM Установка зависимостей
echo Установка pygame...
"%PYTHON_PATH%" -m pip install pygame --user

echo Установка PyOpenGL...
"%PYTHON_PATH%" -m pip install PyOpenGL PyOpenGL_accelerate --user

echo Установка numpy...
"%PYTHON_PATH%" -m pip install numpy --user

echo.
echo ========================================
echo ПРИНУДИТЕЛЬНЫЙ ЗАПУСК НА RTX 3070
echo ========================================
echo.

REM Установка переменных окружения для принудительного использования дискретной видеокарты
set DRI_PRIME=1
set MESA_GL_VERSION_OVERRIDE=4.5
set MESA_GLSL_VERSION_OVERRIDE=450

REM Для NVIDIA
set __GL_SYNC_TO_VBLANK=0
set __GL_THREADED_OPTIMIZATIONS=1

echo Переменные окружения установлены для RTX 3070
echo.

REM Проверка наличия файла игры
if not exist "MinecraftClone.py" (
    echo ОШИБКА: Файл MinecraftClone.py не найден!
    echo Убедитесь, что файл находится в текущей папке.
    pause
    exit /b 1
)

echo ========================================
echo ЗАПУСК ИГРЫ
echo ========================================
echo.
echo Исправления в этой версии:
echo - Уменьшена чувствительность мыши в 5 раз
echo - Скорость движения WASD увеличена в 1.5 раза
echo - Скорость подъема/спуска увеличена в 3 раза
echo - Исправлена отрисовка граней блоков
echo - Улучшена система коллизий
echo - Более точный рейкаст для взаимодействия
echo.
echo Управление:
echo WASD - движение
echo Мышь - осмотр
echo Пробел - вверх
echo Shift - вниз
echo ЛКМ - разрушить блок
echo ПКМ - разместить блок
echo 1-5 - выбор типа блока
echo ESC - пауза/выход
echo.

REM Запуск игры
echo Запуск Minecraft Clone 3D...
"%PYTHON_PATH%" MinecraftClone.py

echo.
echo Игра завершена.
pause
