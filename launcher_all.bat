@echo off
REM Скрипт выбора версии для запуска

echo ========================================
echo КАМЕНЬ, БУМАГА, НОЖНИЦЫ
echo ========================================
echo.
echo Выберите версию для запуска:
echo.
echo [1] v1.0 - Базовая версия (статистика)
echo [2] v2.0 - С таблицей лидеров
echo [3] v3.0 - С темами оформления 🎨
echo [4] Запустить все версии подряд
echo [Q] Выход
echo.

set /p choice="Ваш выбор (1/2/3/4/Q): "

if "%choice%"=="1" goto v1
if "%choice%"=="2" goto v2
if "%choice%"=="3" goto v3
if "%choice%"=="4" goto all
if /i "%choice%"=="Q" goto end

echo Неверный выбор!
pause
goto end

:v1
echo.
echo ========================================
echo v1.0 - Базовая версия (статистика)
echo ========================================
echo.
python rock_paper_scissors.py
goto end

:v2
echo.
echo ========================================
echo v2.0 - Улучшенная версия (таблица лидеров)
echo ========================================
echo.
python rock_paper_scissors_leaderboard.py
goto end

:v3
echo.
echo ========================================
echo v3.0 - С темами оформления 🎨
echo ========================================
echo.
python rock_paper_scissors_themes.py
goto end

:all
echo.
echo ========================================
echo Запуск всех версий по очереди
echo ========================================
echo.
echo [1/3] Запуск v1.0...
python rock_paper_scissors.py
echo.
echo [2/3] Запуск v2.0...
python rock_paper_scissors_leaderboard.py
echo.
echo [3/3] Запуск v3.0...
python rock_paper_scissors_themes.py
goto end

:end
