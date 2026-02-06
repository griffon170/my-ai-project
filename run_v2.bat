@echo off
REM Скрипт запуска улучшенной версии с таблицей лидеров

echo ========================================
echo КАМЕНЬ, БУМАГА, НОЖНИЦЫ v2.0 🏆
echo ========================================
echo.
echo Новые возможности:
echo - Таблица лидеров (L)
echo - 3 режима сортировки
echo - Медали для призеров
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
echo Запуск улучшенной версии с таблицей лидеров...
echo.
python rock_paper_scissors_leaderboard.py

if errorlevel 1 (
    echo.
    echo Произошла ошибка при запуске игры.
    pause
)
