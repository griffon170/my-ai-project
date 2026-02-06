@echo off
REM Скрипт запуска v3.0 с темами оформления

echo ========================================
echo КАМЕНЬ, БУМАГА, НОЖНИЦЫ v3.0 🎨
echo ========================================
echo.
echo Новые возможности:
echo - 6 тем оформления
echo - Экран настроек (S)
echo - Переключение звука
echo - Сохранение настроек
echo ========================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Ошибка: Python не установлен или не найден в PATH
    echo Пожалуйста, установите Python с https://python.org
    pause
    exit /b 1
)

REM Проверка зависимостей
echo Проверка зависимостей...
pip show pygame >nul 2>&1
if errorlevel 1 (
    echo Pygame не установлен. Установка зависимостей...
    pip install -r requirements.txt
)

pip show numpy >nul 2>&1
if errorlevel 1 (
    echo NumPy не установлен. Установка зависимостей...
    pip install numpy
)

echo.
echo Запуск v3.0 с темами оформления...
echo.
python rock_paper_scissors_themes.py

if errorlevel 1 (
    echo.
    echo Произошла ошибка при запуске игры.
    pause
)
