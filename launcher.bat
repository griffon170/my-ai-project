@echo off
REM Скрипт выбора версии для запуска

echo ========================================
echo КАМЕНЬ, БУМАГА, НОЖНИЦЫ
echo ========================================
echo.
echo Выберите версию для запуска:
echo.
echo [1] v1.0 - Базовая версия (статистика)
echo [2] v2.0 - Улучшенная версия (таблица лидеров)
echo [3] Обе версии
echo [Q] Выход
echo.

set /p choice="Ваш выбор (1/2/3/Q): "

if "%choice%"=="1" goto v1
if "%choice%"=="2" goto v2
if "%choice%"=="3" goto both
if /i "%choice%"=="Q" goto end

echo Неверный выбор!
pause
goto end

:v1
echo.
echo Запуск v1.0 - Базовая версия...
echo.
python rock_paper_scissors.py
goto end

:v2
echo.
echo Запуск v2.0 - Улучшенная версия с таблицей лидеров...
echo.
python rock_paper_scissors_leaderboard.py
goto end

:both
echo.
echo ========================================
echo v1.0 - Базовая версия
echo ========================================
echo.
python rock_paper_scissors.py
echo.
echo ========================================
echo v2.0 - Улучшенная версия с таблицей лидеров
echo ========================================
echo.
python rock_paper_scissors_leaderboard.py
goto end

:end
