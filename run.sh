#!/bin/bash

# Скрипт быстрого запуска игры на Linux/macOS

echo "========================================"
echo "КАМЕНЬ, БУМАГА, НОЖНИЦЫ"
echo "========================================"
echo ""

# Проверка наличия Python
if ! command -v python3 &> /dev/null; then
    echo "Ошибка: Python не установлен"
    echo "Пожалуйста, установите Python"
    exit 1
fi

# Проверка зависимостей
echo "Проверка зависимостей..."
if ! python3 -c "import pygame" &> /dev/null; then
    echo "Pygame не установлен. Установка зависимостей..."
    pip3 install -r requirements.txt
fi

if ! python3 -c "import numpy" &> /dev/null; then
    echo "NumPy не установлен. Установка зависимостей..."
    pip3 install numpy
fi

echo ""
echo "Запуск игры..."
echo ""
python3 rock_paper_scissors.py
