#!/usr/bin/env python3
"""
Тестовый скрипт для проверки зависимостей и компонентов игры
"""

import sys

def test_python_version():
    """Проверка версии Python"""
    print("Проверка версии Python...")
    if sys.version_info >= (3, 7):
        print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} - подходит")
        return True
    else:
        print(f"❌ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} - требуется 3.7 или выше")
        return False

def test_pygame():
    """Проверка Pygame"""
    print("\nПроверка Pygame...")
    try:
        import pygame
        print(f"✅ Pygame {pygame.version.ver} - установлен")
        return True
    except ImportError:
        print("❌ Pygame не установлен")
        print("   Установка: pip install pygame")
        return False

def test_numpy():
    """Проверка NumPy"""
    print("\nПроверка NumPy...")
    try:
        import numpy as np
        print(f"✅ NumPy {np.__version__} - установлен (для звуковых эффектов)")
        return True
    except ImportError:
        print("⚠️  NumPy не установлен (звуковые эффекты будут отключены)")
        print("   Установка: pip install numpy")
        return False

def test_modules():
    """Проверка остальных модулей"""
    print("\nПроверка стандартных модулей...")
    modules = ['json', 'os', 'math', 'random', 'datetime', 'collections']

    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module} - доступен")
        except ImportError:
            print(f"❌ {module} - недоступен")
            all_ok = False

    return all_ok

def test_game_file():
    """Проверка наличия основного файла игры"""
    print("\nПроверка файлов проекта...")
    import os

    if os.path.exists('rock_paper_scissors.py'):
        print("✅ rock_paper_scissors.py - найден")
        return True
    else:
        print("❌ rock_paper_scissors.py - не найден")
        return False

def test_sound_system():
    """Тест звуковой системы"""
    print("\nТест звуковой системы...")
    try:
        import pygame
        import numpy as np

        # Инициализация pygame mixer
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        print("✅ Pygame mixer инициализирован")

        # Тест создания простого тона
        sample_rate = 22050
        duration = 0.1
        t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
        wave = np.sin(2 * np.pi * 440 * t) * 0.5
        wave = (wave * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        sound = pygame.sndarray.make_sound(stereo_wave)
        print("✅ Создание звука - успешно")

        return True
    except Exception as e:
        print(f"⚠️  Ошибка звуковой системы: {e}")
        return False

def main():
    """Запуск всех тестов"""
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ ПРИЛОЖЕНИЯ КАМЕНЬ, БУМАГА, НОЖНИЦЫ")
    print("=" * 60)

    results = []
    results.append(("Python версия", test_python_version()))
    results.append(("Pygame", test_pygame()))
    results.append(("NumPy", test_numpy()))
    results.append(("Стандартные модули", test_modules()))
    results.append(("Файлы проекта", test_game_file()))

    if results[1][1] and results[2][1]:
        results.append(("Звуковая система", test_sound_system()))

    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ")
    print("=" * 60)

    for name, result in results:
        status = "✅ Пройден" if result else "❌ Не пройден"
        print(f"{name}: {status}")

    # Общий результат
    critical_passed = all(result for name, result in results[:5])

    print("\n" + "=" * 60)
    if critical_passed:
        print("🎉 Приложение готово к запуску!")
        print("=" * 60)
        print("\nЗапуск игры:")
        print("  python rock_paper_scissors.py")
        print("\nили используйте скрипты:")
        print("  Windows: run.bat")
        print("  Linux/macOS: run.sh")
        return 0
    else:
        print("❌ Установите необходимые зависимости перед запуском")
        print("=" * 60)
        return 1

if __name__ == "__main__":
    sys.exit(main())
