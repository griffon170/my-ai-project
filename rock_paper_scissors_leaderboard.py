#!/usr/bin/env python3
"""
Камень, Ножницы, Бумага - Улучшенная версия с таблицей лидеров!
"""

import pygame
import sys
import json
import os
import math
import random
from datetime import datetime
from collections import Counter

# Проверка наличия NumPy для звуковых эффектов
NUMPY_AVAILABLE = True
try:
    import numpy as np
except ImportError:
    NUMPY_AVAILABLE = False
    print("[WARNING] NumPy не найден. Звуковые эффекты будут отключены.")
    print("Для включения звуков установите NumPy: pip install numpy")

# ==================== КОНСТАНТЫ ====================

# Размеры экрана
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
MIN_WIDTH = 800
MIN_HEIGHT = 600
FPS = 60

# Цветовая схема (Dark Mode)
COLORS = {
    'bg': (20, 20, 30),           # Темный фон
    'surface': (35, 38, 50),      # Поверхности панелей
    'primary': (99, 102, 241),    # Основной акцент (фиолетовый)
    'primary_hover': (120, 124, 255),  # Акцент при наведении
    'win': (34, 197, 94),         # Зеленый для победы
    'loss': (239, 68, 68),        # Красный для поражения
    'draw': (251, 191, 36),       # Желтый для ничьи
    'text': (255, 255, 255),      # Белый текст
    'text_secondary': (156, 163, 175),  # Серый вторичный текст
    'input_bg': (46, 49, 58),     # Фон поля ввода
    'input_border': (99, 102, 241),  # Граница поля ввода
    'input_error': (239, 68, 68),    # Ошибка валидации
    'button': (99, 102, 241),     # Кнопка
    'button_hover': (120, 124, 255),  # Кнопка при наведении
    'success': (34, 197, 94),     # Успех
    'panel': (30, 32, 40),        # Панель
    'border': (55, 58, 70),       # Граница
    'gold': (255, 215, 0),        # Золото (1 место)
    'silver': (192, 192, 192),    # Серебро (2 место)
    'bronze': (205, 127, 50),    # Бронза (3 место)
    'highlight': (99, 102, 241),  # Подсветка текущего игрока
}

# Игровые константы
WINNING_SCORE = 5
ANIMATION_DURATION = 1000  # мс

# Выборы в игре
CHOICES = {
    'rock': {
        'emoji': '🪨',
        'name': 'КАМЕНЬ',
        'beats': 'scissors'
    },
    'paper': {
        'emoji': '📄',
        'name': 'БУМАГА',
        'beats': 'rock'
    },
    'scissors': {
        'emoji': '✂️',
        'name': 'НОЖНИЦЫ',
        'beats': 'paper'
    }
}

# Дни недели на русском
DAYS_RUSSIAN = {
    0: 'Понедельник',
    1: 'Вторник',
    2: 'Среда',
    3: 'Четверг',
    4: 'Пятница',
    5: 'Суббота',
    6: 'Воскресенье'
}

# Состояния игры
STATE_LOGIN = 'login'
STATE_GAME = 'game'
STATE_STATS = 'stats'
STATE_LEADERBOARD = 'leaderboard'
STATE_ROUND_RESULT = 'round_result'

# Режимы сортировки таблицы лидеров
SORT_BY_WINS = 'wins'
SORT_BY_WIN_RATE = 'win_rate'
SORT_BY_GAMES = 'games'
SORT_OPTIONS = {
    SORT_BY_WINS: 'По победам',
    SORT_BY_WIN_RATE: 'По проценту',
    SORT_BY_GAMES: 'По играм'
}

# ==================== МЕНЕДЖЕР ДАННЫХ ====================

class GameDataManager:
    """Управление сохранением и загрузкой данных игры"""

    def __init__(self):
        self.filename = 'game_data.json'
        self.data = self._load_data()

    def _load_data(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Ошибка загрузки данных: {e}")
                return self._get_empty_data()
        return self._get_empty_data()

    def _get_empty_data(self):
        """Возвращает пустую структуру данных"""
        return {
            'players': {},
            'sessions': []
        }

    def save_data(self):
        """Сохранение данных в JSON файл"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"Ошибка сохранения данных: {e}")
            return False

    def get_player(self, player_name):
        """Получение профиля игрока"""
        if player_name not in self.data['players']:
            self.data['players'][player_name] = self._create_player_profile()
        return self.data['players'][player_name]

    def _create_player_profile(self):
        """Создание нового профиля игрока"""
        return {
            'total_games': 0,
            'wins': 0,
            'losses': 0,
            'draws': 0,
            'move_counts': {'rock': 0, 'paper': 0, 'scissors': 0},
            'favorite_move': None,
            'weekly_patterns': {day: {'wins': 0, 'games': 0} for day in DAYS_RUSSIAN.values()},
            'best_day': None,
            'best_day_wins': 0,
            'win_rate': 0.0,
            'sessions': []
        }

    def update_player_stats(self, player_name, player_choice, result, ai_choice):
        """Обновление статистики игрока после раунда"""
        player = self.get_player(player_name)

        # Обновление базовой статистики
        player['total_games'] += 1

        if result == 'win':
            player['wins'] += 1
        elif result == 'loss':
            player['losses'] += 1
        else:
            player['draws'] += 1

        # Обновление счетчика ходов
        player['move_counts'][player_choice] += 1

        # Определение любимого хода с использованием Counter
        move_counts = player['move_counts']
        total_moves = sum(move_counts.values())

        if total_moves > 0:
            counter = Counter(move_counts)
            most_common = counter.most_common(1)[0]
            player['favorite_move'] = most_common[0]

        # Обновление еженедельной статистики
        today = datetime.now()
        day_name = DAYS_RUSSIAN[today.weekday()]
        player['weekly_patterns'][day_name]['games'] += 1

        if result == 'win':
            player['weekly_patterns'][day_name]['wins'] += 1

        # Обновление лучшего дня
        best_day = None
        best_day_wins = 0

        for day, stats in player['weekly_patterns'].items():
            if stats['wins'] > best_day_wins:
                best_day = day
                best_day_wins = stats['wins']

        player['best_day'] = best_day
        player['best_day_wins'] = best_day_wins

        # Расчет процента побед
        if player['total_games'] > 0:
            player['win_rate'] = round((player['wins'] / player['total_games']) * 100, 1)

        self.save_data()

    def save_session(self, player_name, player_score, ai_score, moves):
        """Сохранение завершенной игровой сессии"""
        player = self.get_player(player_name)

        session = {
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'player_score': player_score,
            'ai_score': ai_score,
            'moves': moves,
            'winner': 'player' if player_score > ai_score else 'ai' if ai_score > player_score else 'draw'
        }

        player['sessions'].append(session)
        self.data['sessions'].append(session)
        self.save_data()

    def get_leaderboard(self, sort_by=SORT_BY_WINS, limit=10):
        """Получение таблицы лидеров"""
        players_data = []

        for player_name, player_stats in self.data['players'].items():
            players_data.append({
                'name': player_name,
                'total_games': player_stats['total_games'],
                'wins': player_stats['wins'],
                'losses': player_stats['losses'],
                'draws': player_stats['draws'],
                'win_rate': player_stats['win_rate']
            })

        # Сортировка
        if sort_by == SORT_BY_WINS:
            players_data.sort(key=lambda x: (-x['wins'], -x['win_rate'], -x['total_games']))
        elif sort_by == SORT_BY_WIN_RATE:
            # Сортируем только игроков с минимум 5 играми
            players_data = [p for p in players_data if p['total_games'] >= 5]
            players_data.sort(key=lambda x: (-x['win_rate'], -x['wins'], -x['total_games']))
        elif sort_by == SORT_BY_GAMES:
            players_data.sort(key=lambda x: (-x['total_games'], -x['wins'], -x['win_rate']))

        return players_data[:limit]

# ==================== МЕНЕДЖЕР ЗВУКОВ ====================

class SoundManager:
    """Управление звуковыми эффектами с fallback при отсутствии NumPy"""

    def __init__(self):
        self.enabled = NUMPY_AVAILABLE
        self.sounds = {}

        if self.enabled:
            self._create_sounds()

    def _create_sounds(self):
        """Создание звуковых эффектов с помощью NumPy"""
        try:
            # Звук победы (последовательность тонов)
            self.sounds['win'] = self._create_tone_sequence([523.25, 659.25, 783.99, 1046.50], 0.15)

            # Звук поражения (нисходящая мелодия)
            self.sounds['loss'] = self._create_tone_sequence([392.00, 349.23, 329.63, 293.66], 0.2)

            # Звук ничьи (один тон)
            self.sounds['draw'] = self._create_tone(440.0, 0.15)

            # Звук клика по кнопке
            self.sounds['click'] = self._create_tone(880.0, 0.05, volume=0.3)

            print("Звуковые эффекты успешно созданы")
        except Exception as e:
            print(f"Ошибка создания звуков: {e}")
            self.enabled = False

    def _create_tone(self, frequency, duration, volume=0.5):
        """Создание тона заданной частоты"""
        if not NUMPY_AVAILABLE:
            return None

        import numpy as np
        sample_rate = 22050
        t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

        wave = np.sin(2 * np.pi * frequency * t) * volume

        # Добавление затухания
        decay = np.linspace(1, 0, len(wave))
        wave = wave * decay

        # Конвертация в 16-bit signed integers
        wave = (wave * 32767).astype(np.int16)

        # Создание стерео звука
        stereo_wave = np.column_stack((wave, wave))

        return pygame.sndarray.make_sound(stereo_wave)

    def _create_tone_sequence(self, frequencies, duration):
        """Создание последовательности тонов"""
        if not frequencies or not NUMPY_AVAILABLE:
            return None

        import numpy as np
        sample_rate = 22050
        samples_per_tone = int(sample_rate * duration / len(frequencies))

        wave_sequence = np.array([], dtype=np.float32)

        for freq in frequencies:
            t = np.linspace(0, duration / len(frequencies), samples_per_tone, endpoint=False)
            wave = np.sin(2 * np.pi * freq * t) * 0.5

            # Затухание
            decay = np.linspace(1, 0, len(wave))
            wave = wave * decay

            wave_sequence = np.concatenate([wave_sequence, wave])

        # Конвертация
        wave_sequence = (wave_sequence * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave_sequence, wave_sequence))

        return pygame.sndarray.make_sound(stereo_wave)

    def play(self, sound_name):
        """Воспроизведение звука"""
        if self.enabled and sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except Exception as e:
                print(f"Ошибка воспроизведения звука: {e}")

# ==================== UI КОМПОНЕНТЫ ====================

class Button:
    """Кнопка с адаптивным размером и анимацией"""

    def __init__(self, x, y, width, height, text, callback,
                 font_size=28, color=None, hover_color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.font_size = font_size
        self.color = color or COLORS['button']
        self.hover_color = hover_color or COLORS['button_hover']
        self.base_color = self.color
        self.hovered = False
        self.pressed = False
        self.animation_offset = 0

        self.font = pygame.font.Font(None, font_size)
        self.update_surface()

    def update_surface(self):
        """Обновление текстовой поверхности"""
        y_offset = self.animation_offset if self.pressed else 0
        self.text_surface = self.font.render(self.text, True, COLORS['text'])
        self.text_rect = self.text_surface.get_rect(
            center=(self.rect.centerx, self.rect.centery + y_offset)
        )

    def handle_event(self, event):
        """Обработка событий"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.hovered:
                self.pressed = True
                self.animation_offset = 2
                self.update_surface()
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.pressed and self.hovered:
                self.pressed = False
                self.animation_offset = 0
                self.update_surface()
                if self.callback:
                    self.callback()

    def draw(self, surface):
        """Отрисовка кнопки"""
        # Выбор цвета
        if self.pressed:
            color = tuple(max(0, c - 20) for c in self.color)
        elif self.hovered:
            color = self.hover_color
        else:
            color = self.color

        # Отрисовка кнопки с закругленными углами
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['border'], self.rect, 2, border_radius=8)

        # Отрисовка текста
        surface.blit(self.text_surface, self.text_rect)

class InputField:
    """Поле ввода с валидацией"""

    def __init__(self, x, y, width, height, placeholder="",
                 max_length=20, font_size=28):
        self.rect = pygame.Rect(x, y, width, height)
        self.placeholder = placeholder
        self.max_length = max_length
        self.text = ""
        self.focused = False
        self.font_size = font_size
        self.error_message = ""
        self.valid = True

        self.font = pygame.font.Font(None, font_size)
        self.placeholder_font = pygame.font.Font(None, int(font_size * 0.9))
        self.update_surface()

    def update_surface(self):
        """Обновление текстовой поверхности"""
        if self.text:
            self.text_surface = self.font.render(self.text, True, COLORS['text'])
        else:
            self.text_surface = self.placeholder_font.render(
                self.placeholder, True, COLORS['text_secondary']
            )

        self.text_rect = self.text_surface.get_rect(
            centery=self.rect.centery, left=self.rect.x + 12
        )

    def handle_event(self, event):
        """Обработка событий"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.focused = self.rect.collidepoint(event.pos)

        elif event.type == pygame.KEYDOWN and self.focused:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                self.focused = False
            elif len(self.text) < self.max_length and event.unicode.isalnum():
                self.text += event.unicode

        self.update_surface()

    def validate(self):
        """Валидация ввода"""
        if len(self.text) < 2:
            self.error_message = "Минимум 2 символа"
            self.valid = False
            return False
        elif not self.text.isalnum():
            self.error_message = "Только буквы и цифры"
            self.valid = False
            return False
        else:
            self.error_message = ""
            self.valid = True
            return True

    def draw(self, surface):
        """Отрисовка поля ввода"""
        # Фон
        pygame.draw.rect(surface, COLORS['input_bg'], self.rect, border_radius=6)

        # Граница (красная при ошибке)
        border_color = COLORS['input_error'] if not self.valid else (
            COLORS['input_border'] if self.focused else COLORS['border']
        )
        pygame.draw.rect(surface, border_color, self.rect, 2, border_radius=6)

        # Текст
        surface.blit(self.text_surface, self.text_rect)

        # Курсор при фокусе
        if self.focused and self.text:
            cursor_x = self.text_rect.right + 5
            pygame.draw.line(
                surface, COLORS['text'],
                (cursor_x, self.rect.y + 8),
                (cursor_x, self.rect.y + self.rect.height - 8),
                2
            )

        # Сообщение об ошибке
        if self.error_message:
            error_surface = self.placeholder_font.render(
                self.error_message, True, COLORS['input_error']
            )
            error_rect = error_surface.get_rect(
                midtop=(self.rect.centerx, self.rect.bottom + 5)
            )
            surface.blit(error_surface, error_rect)

# ==================== КЛАСС ИГРЫ ====================

class RockPaperScissorsGame:
    """Основной класс игры"""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("КАМЕНЬ, БУМАГА, НОЖНИЦЫ 🏆")

        # Создание окна
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
        self.clock = pygame.time.Clock()
        self.running = True

        # Масштабный коэффициент для адаптивного интерфейса
        self.scale_x = 1.0
        self.scale_y = 1.0
        self.update_scale()

        # Менеджеры
        self.data_manager = GameDataManager()
        self.sound_manager = SoundManager()

        # Состояние игры
        self.state = STATE_LOGIN
        self.player_name = ""
        self.player_score = 0
        self.ai_score = 0
        self.last_moves = []
        self.current_session_moves = []
        self.round_result = None
        self.round_result_start_time = 0

        # Таблица лидеров
        self.leaderboard_sort_mode = SORT_BY_WINS

        # UI элементы
        self.login_input = None
        self.game_buttons = []
        self.control_buttons = []
        self.back_button = None
        self.leaderboard_buttons = []
        self.nav_buttons = []

        # Инициализация UI
        self.setup_login_ui()

    def update_scale(self):
        """Обновление масштабных коэффициентов"""
        current_width, current_height = self.screen.get_size()
        self.scale_x = current_width / SCREEN_WIDTH
        self.scale_y = current_height / SCREEN_HEIGHT

    def scale_rect(self, x, y, width, height):
        """Масштабирование прямоугольника"""
        return (
            int(x * self.scale_x),
            int(y * self.scale_y),
            int(width * self.scale_x),
            int(height * self.scale_y)
        )

    # ==================== UI НАСТРОЙКИ ====================

    def setup_login_ui(self):
        """Настройка UI для экрана логина"""
        input_rect = self.scale_rect(
            SCREEN_WIDTH // 2 - 200,
            SCREEN_HEIGHT // 2 - 50,
            400,
            50
        )
        self.login_input = InputField(
            input_rect[0], input_rect[1], input_rect[2], input_rect[3],
            placeholder="Введите имя игрока",
            max_length=20
        )

    def setup_game_ui(self):
        """Настройка UI для игрового экрана"""
        self.game_buttons = []
        self.control_buttons = []

        # Кнопки выбора
        button_width = 220
        button_height = 120
        button_spacing = 30
        total_width = button_width * 3 + button_spacing * 2
        start_x = (SCREEN_WIDTH - total_width) // 2
        button_y = SCREEN_HEIGHT // 2 - button_height // 2

        for i, (choice_key, choice_data) in enumerate(CHOICES.items()):
            x = start_x + i * (button_width + button_spacing)
            btn = Button(
                x, button_y, button_width, button_height,
                f"{choice_data['emoji']}\n{choice_data['name']}",
                lambda c=choice_key: self.player_move(c),
                font_size=32
            )
            self.game_buttons.append(btn)

        # Кнопки управления
        control_width = 150
        control_height = 50
        control_y = SCREEN_HEIGHT - 80

        reset_btn = Button(
            SCREEN_WIDTH // 2 - control_width - 20, control_y,
            control_width, control_height,
            "СБРОС", self.reset_game,
            font_size=24
        )

        exit_btn = Button(
            SCREEN_WIDTH // 2 + 20, control_y,
            control_width, control_height,
            "ВЫХОД", self.exit_game,
            font_size=24
        )

        self.control_buttons = [reset_btn, exit_btn]

        # Кнопки навигации
        stats_btn = Button(
            20, SCREEN_HEIGHT - 80,
            120, 50,
            "СТАТИСТИКА", self.show_stats,
            font_size=20
        )

        leaderboard_btn = Button(
            150, SCREEN_HEIGHT - 80,
            150, 50,
            "🏆 ЛИДЕРЫ", self.show_leaderboard,
            font_size=20
        )

        self.nav_buttons = [stats_btn, leaderboard_btn]

    def setup_stats_ui(self):
        """Настройка UI для экрана статистики"""
        back_btn = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80,
            200, 50,
            "НАЗАД (ESC)", self.back_to_game,
            font_size=24
        )
        self.back_button = back_btn

    def setup_leaderboard_ui(self):
        """Настройка UI для экрана таблицы лидеров"""
        self.leaderboard_buttons = []

        # Кнопки сортировки
        button_width = 180
        button_height = 40
        button_spacing = 10
        start_x = SCREEN_WIDTH // 2 - (button_width * 3 + button_spacing * 2) // 2

        for i, (sort_mode, label) in enumerate(SORT_OPTIONS.items()):
            x = start_x + i * (button_width + button_spacing)
            btn = Button(
                x, 100, button_width, button_height,
                label,
                lambda m=sort_mode: self.change_leaderboard_sort(m),
                font_size=20
            )
            self.leaderboard_buttons.append(btn)

        # Кнопка возврата
        back_btn = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80,
            200, 50,
            "НАЗАД (ESC)", self.back_to_game,
            font_size=24
        )
        self.back_button = back_btn

    # ==================== ИГРОВАЯ ЛОГИКА ====================

    def player_move(self, player_choice):
        """Обработка хода игрока"""
        if self.player_score >= WINNING_SCORE or self.ai_score >= WINNING_SCORE:
            return

        # Ход AI (случайный выбор)
        ai_choice = random.choice(list(CHOICES.keys()))

        # Определение результата
        result = self.determine_winner(player_choice, ai_choice)

        # Обновление статистики
        self.data_manager.update_player_stats(
            self.player_name, player_choice, result, ai_choice
        )

        # Обновление счета
        if result == 'win':
            self.player_score += 1
            self.sound_manager.play('win')
        elif result == 'loss':
            self.ai_score += 1
            self.sound_manager.play('loss')
        else:
            self.sound_manager.play('draw')

        # Сохранение хода
        move_data = {
            'player': player_choice,
            'ai': ai_choice,
            'result': result
        }
        self.last_moves = [move_data]
        self.current_session_moves.append(move_data)

        # Сохранение результата для отображения
        self.round_result = result
        self.round_result_start_time = pygame.time.get_ticks()

        # Проверка завершения сессии
        if self.player_score >= WINNING_SCORE or self.ai_score >= WINNING_SCORE:
            self.data_manager.save_session(
                self.player_name,
                self.player_score,
                self.ai_score,
                self.current_session_moves
            )
            # Сброс для новой сессии через короткую задержку
            pygame.time.set_timer(pygame.USEREVENT, 2000)

    def determine_winner(self, player_choice, ai_choice):
        """Определение победителя"""
        if player_choice == ai_choice:
            return 'draw'

        if CHOICES[player_choice]['beats'] == ai_choice:
            return 'win'
        else:
            return 'loss'

    def reset_game(self):
        """Сброс текущей игры"""
        self.sound_manager.play('click')
        self.player_score = 0
        self.ai_score = 0
        self.last_moves = []
        self.current_session_moves = []
        self.round_result = None

    def exit_game(self):
        """Выход из игры"""
        self.sound_manager.play('click')
        self.running = False

    def back_to_game(self):
        """Возврат к игре"""
        self.sound_manager.play('click')
        self.state = STATE_GAME

    def show_stats(self):
        """Показать статистику"""
        self.sound_manager.play('click')
        self.state = STATE_STATS
        self.setup_stats_ui()

    def show_leaderboard(self):
        """Показать таблицу лидеров"""
        self.sound_manager.play('click')
        self.state = STATE_LEADERBOARD
        self.setup_leaderboard_ui()

    def change_leaderboard_sort(self, sort_mode):
        """Изменить режим сортировки таблицы лидеров"""
        self.sound_manager.play('click')
        self.leaderboard_sort_mode = sort_mode

    def login_player(self):
        """Вход игрока в систему"""
        if self.login_input and self.login_input.validate():
            self.player_name = self.login_input.text.upper()
            self.state = STATE_GAME
            self.setup_game_ui()
            self.sound_manager.play('click')

    # ==================== ОТРИСОВКА ====================

    def draw_login_screen(self):
        """Отрисовка экрана логина"""
        self.screen.fill(COLORS['bg'])

        # Заголовок
        title_font = pygame.font.Font(None, 60)
        title_surface = title_font.render(
            "ДОБРО ПОЖАЛОВАТЬ В ИГРУ!", True, COLORS['text']
        )
        title_rect = title_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)
        )
        self.screen.blit(title_surface, title_rect)

        # Подзаголовок
        subtitle_font = pygame.font.Font(None, 36)
        subtitle_surface = subtitle_font.render(
            "КАМЕНЬ, БУМАГА, НОЖНИЦЫ 🏆", True, COLORS['text_secondary']
        )
        subtitle_rect = subtitle_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 60)
        )
        self.screen.blit(subtitle_surface, subtitle_rect)

        # Поле ввода
        if self.login_input:
            self.login_input.draw(self.screen)

        # Кнопка входа
        enter_btn = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50,
            200, 60,
            "ВОЙТИ", self.login_player,
            font_size=28
        )
        enter_btn.handle_event(
            pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
        )
        enter_btn.draw(self.screen)

        # Инструкция
        info_font = pygame.font.Font(None, 28)
        info_surface = info_font.render(
            "Нажмите Enter для входа", True, COLORS['text_secondary']
        )
        info_rect = info_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        )
        self.screen.blit(info_surface, info_rect)

        pygame.display.flip()

    def draw_game_screen(self):
        """Отрисовка игрового экрана"""
        self.screen.fill(COLORS['bg'])

        # Заголовок с информацией о игроке и счете
        header_font = pygame.font.Font(None, 40)
        header_text = f"ИГРОК: {self.player_name}    СЧЕТ: {self.player_score} - {self.ai_score}"
        header_surface = header_font.render(header_text, True, COLORS['text'])
        header_rect = header_surface.get_rect(
            center=(SCREEN_WIDTH // 2, 50)
        )
        self.screen.blit(header_surface, header_rect)

        # Подсказка
        info_font = pygame.font.Font(None, 28)
        info_surface = info_font.render(
            "Первый до 5 побед выигрывает!",
            True, COLORS['text_secondary']
        )
        info_rect = info_surface.get_rect(
            center=(SCREEN_WIDTH // 2, 90)
        )
        self.screen.blit(info_surface, info_rect)

        # Игровые кнопки
        for btn in self.game_buttons:
            btn.draw(self.screen)

        # Отображение последнего хода
        if self.last_moves and self.round_result:
            self.draw_round_result()

        # Кнопки управления
        for btn in self.control_buttons:
            btn.draw(self.screen)

        # Кнопки навигации
        for btn in self.nav_buttons:
            btn.draw(self.screen)

        pygame.display.flip()

    def draw_round_result(self):
        """Отрисовка результата раунда с анимацией"""
        move_data = self.last_moves[0]
        current_time = pygame.time.get_ticks()

        # Проверка времени отображения
        time_elapsed = current_time - self.round_result_start_time

        # Анимация пульсации
        if time_elapsed < ANIMATION_DURATION:
            pulse = 1.0 + 0.15 * math.sin(time_elapsed / 200)
        else:
            pulse = 1.0

        # Текст результата
        player_emoji = CHOICES[move_data['player']]['emoji']
        ai_emoji = CHOICES[move_data['ai']]['emoji']
        player_name = CHOICES[move_data['player']]['name']
        ai_name = CHOICES[move_data['ai']]['name']

        # Цвет результата
        if move_data['result'] == 'win':
            result_color = COLORS['win']
            result_text = "ПОБЕДА!"
        elif move_data['result'] == 'loss':
            result_color = COLORS['loss']
            result_text = "ПОРАЖЕНИЕ!"
        else:
            result_color = COLORS['draw']
            result_text = "НИЧЬЯ!"

        # Шрифт результата
        result_font = pygame.font.Font(None, int(60 * pulse))
        result_surface = result_font.render(result_text, True, result_color)
        result_rect = result_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)
        )
        self.screen.blit(result_surface, result_rect)

        # Детали хода
        detail_font = pygame.font.Font(None, int(32 * pulse))
        detail_text = f"Вы: {player_emoji} {player_name}  vs  AI: {ai_emoji} {ai_name}"
        detail_surface = detail_font.render(detail_text, True, COLORS['text'])
        detail_rect = detail_surface.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 160)
        )
        self.screen.blit(detail_surface, detail_rect)

    def draw_stats_screen(self):
        """Отрисовка экрана статистики"""
        self.screen.fill(COLORS['bg'])

        # Заголовок
        title_font = pygame.font.Font(None, 50)
        title_surface = title_font.render(
            "СТАТИСТИКА", True, COLORS['text']
        )
        title_rect = title_surface.get_rect(
            center=(SCREEN_WIDTH // 2, 50)
        )
        self.screen.blit(title_surface, title_rect)

        # Получение статистики игрока
        player_stats = self.data_manager.get_player(self.player_name)

        # Панель статистики
        panel_rect = pygame.Rect(
            SCREEN_WIDTH // 2 - 400,
            100,
            800,
            SCREEN_HEIGHT - 200
        )
        pygame.draw.rect(self.screen, COLORS['panel'], panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, COLORS['border'], panel_rect, 2, border_radius=12)

        # Отрисовка статистики
        self.draw_player_stats(player_stats, panel_rect)

        # Кнопка возврата
        if self.back_button:
            self.back_button.draw(self.screen)

        pygame.display.flip()

    def draw_player_stats(self, stats, panel_rect):
        """Отрисовка статистики игрока"""
        font_large = pygame.font.Font(None, 36)
        font_medium = pygame.font.Font(None, 28)
        font_small = pygame.font.Font(None, 24)

        y_offset = panel_rect.y + 30
        line_height = 35

        # Основная статистика
        stats_lines = [
            ("Игрок:", self.player_name, COLORS['text']),
            ("Всего игр:", str(stats['total_games']), COLORS['text']),
            ("Побед:", str(stats['wins']), COLORS['win']),
            ("Поражений:", str(stats['losses']), COLORS['loss']),
            ("Ничьих:", str(stats['draws']), COLORS['draw']),
            ("Процент побед:", f"{stats['win_rate']}%", COLORS['primary']),
        ]

        for label, value, color in stats_lines:
            label_surface = font_medium.render(label, True, COLORS['text_secondary'])
            value_surface = font_medium.render(value, True, color)

            label_x = panel_rect.x + 30
            value_x = panel_rect.x + 200

            label_rect = label_surface.get_rect(
                left=label_x, top=y_offset
            )
            value_rect = value_surface.get_rect(
                left=value_x, top=y_offset
            )

            self.screen.blit(label_surface, label_rect)
            self.screen.blit(value_surface, value_rect)

            y_offset += line_height

        # Любимый ход
        y_offset += 20
        if stats['favorite_move']:
            favorite_data = CHOICES[stats['favorite_move']]
            favorite_text = f"Любимый ход: {favorite_data['emoji']} {favorite_data['name']}"
            favorite_surface = font_large.render(favorite_text, True, COLORS['primary'])
            favorite_rect = favorite_surface.get_rect(
                left=panel_rect.x + 30, top=y_offset
            )
            self.screen.blit(favorite_surface, favorite_rect)
            y_offset += line_height + 10

        # Лучший день
        if stats['best_day']:
            best_day_text = f"Лучший день: {stats['best_day']} ({stats['best_day_wins']} побед)"
            best_day_surface = font_medium.render(best_day_text, True, COLORS['success'])
            best_day_rect = best_day_surface.get_rect(
                left=panel_rect.x + 30, top=y_offset
            )
            self.screen.blit(best_day_surface, best_day_rect)
            y_offset += line_height + 20

        # Еженедельная статистика
        y_offset += 10
        week_title = font_large.render("Еженедельная статистика:", True, COLORS['text'])
        week_title_rect = week_title.get_rect(
            left=panel_rect.x + 30, top=y_offset
        )
        self.screen.blit(week_title, week_title_rect)
        y_offset += line_height + 10

        # Таблица еженедельной статистики
        days = list(DAYS_RUSSIAN.values())
        col1_x = panel_rect.x + 30
        col2_x = panel_rect.x + 200
        col3_x = panel_rect.x + 350

        for i, day in enumerate(days):
            day_stats = stats['weekly_patterns'][day]

            day_surface = font_small.render(day, True, COLORS['text_secondary'])
            games_surface = font_small.render(f"{day_stats['games']} игр", True, COLORS['text'])
            wins_surface = font_small.render(f"{day_stats['wins']} побед", True,
                                            COLORS['win'] if day_stats['wins'] > 0 else COLORS['text'])

            day_rect = day_surface.get_rect(left=col1_x, top=y_offset + i * 30)
            games_rect = games_surface.get_rect(left=col2_x, top=y_offset + i * 30)
            wins_rect = wins_surface.get_rect(left=col3_x, top=y_offset + i * 30)

            self.screen.blit(day_surface, day_rect)
            self.screen.blit(games_surface, games_rect)
            self.screen.blit(wins_surface, wins_rect)

    def draw_leaderboard_screen(self):
        """Отрисовка экрана таблицы лидеров"""
        self.screen.fill(COLORS['bg'])

        # Заголовок
        title_font = pygame.font.Font(None, 50)
        title_surface = title_font.render(
            "🏆 ТАБЛИЦА ЛИДЕРОВ", True, COLORS['text']
        )
        title_rect = title_surface.get_rect(
            center=(SCREEN_WIDTH // 2, 50)
        )
        self.screen.blit(title_surface, title_rect)

        # Кнопки сортировки
        for btn in self.leaderboard_buttons:
            btn.draw(self.screen)

        # Получение данных таблицы лидеров
        leaderboard = self.data_manager.get_leaderboard(self.leaderboard_sort_mode, limit=10)

        # Панель таблицы лидеров
        panel_rect = pygame.Rect(
            SCREEN_WIDTH // 2 - 400,
            160,
            800,
            450
        )
        pygame.draw.rect(self.screen, COLORS['panel'], panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, COLORS['border'], panel_rect, 2, border_radius=12)

        # Отрисовка таблицы лидеров
        self.draw_leaderboard_table(leaderboard, panel_rect)

        # Кнопка возврата
        if self.back_button:
            self.back_button.draw(self.screen)

        pygame.display.flip()

    def draw_leaderboard_table(self, leaderboard, panel_rect):
        """Отрисовка таблицы лидеров"""
        font_large = pygame.font.Font(None, 32)
        font_medium = pygame.font.Font(None, 28)
        font_small = pygame.font.Font(None, 24)

        # Заголовок таблицы
        y_offset = panel_rect.y + 20

        headers = ["#", "ИГРОК", "ПОБЕДЫ", "%", "ИГРЫ"]
        col_x = [panel_rect.x + 30, panel_rect.x + 80, panel_rect.x + 300, panel_rect.x + 480, panel_rect.x + 620]

        for i, header in enumerate(headers):
            header_surface = font_small.render(header, True, COLORS['text_secondary'])
            header_rect = header_surface.get_rect(left=col_x[i], top=y_offset)
            self.screen.blit(header_surface, header_rect)

        y_offset += 40

        # Список игроков
        for rank, player_data in enumerate(leaderboard, 1):
            # Цвет строки (подсветка для текущего игрока)
            if player_data['name'] == self.player_name:
                row_color = COLORS['highlight']
                row_rect = pygame.Rect(
                    panel_rect.x + 10,
                    y_offset - 5,
                    panel_rect.width - 20,
                    30
                )
                pygame.draw.rect(self.screen, row_color, row_rect, border_radius=5)

            # Место (с цветом медали)
            if rank == 1:
                rank_color = COLORS['gold']
                rank_text = "🥇"
            elif rank == 2:
                rank_color = COLORS['silver']
                rank_text = "🥈"
            elif rank == 3:
                rank_color = COLORS['bronze']
                rank_text = "🥉"
            else:
                rank_color = COLORS['text_secondary']
                rank_text = str(rank)

            rank_surface = font_medium.render(rank_text, True, rank_color)
            rank_rect = rank_surface.get_rect(left=col_x[0], top=y_offset)
            self.screen.blit(rank_surface, rank_rect)

            # Имя игрока
            name_surface = font_medium.render(player_data['name'], True, COLORS['text'])
            name_rect = name_surface.get_rect(left=col_x[1], top=y_offset)
            self.screen.blit(name_surface, name_rect)

            # Победы
            wins_surface = font_medium.render(str(player_data['wins']), True, COLORS['win'])
            wins_rect = wins_surface.get_rect(left=col_x[2], top=y_offset)
            self.screen.blit(wins_surface, wins_rect)

            # Процент побед
            win_rate_surface = font_medium.render(f"{player_data['win_rate']}%", True, COLORS['primary'])
            win_rate_rect = win_rate_surface.get_rect(left=col_x[3], top=y_offset)
            self.screen.blit(win_rate_surface, win_rate_rect)

            # Игры
            games_surface = font_medium.render(str(player_data['total_games']), True, COLORS['text'])
            games_rect = games_surface.get_rect(left=col_x[4], top=y_offset)
            self.screen.blit(games_surface, games_rect)

            y_offset += 35

        # Если таблица пуста
        if not leaderboard:
            empty_text = "Пока нет игроков в рейтинге"
            empty_surface = font_medium.render(empty_text, True, COLORS['text_secondary'])
            empty_rect = empty_surface.get_rect(
                center=(panel_rect.centerx, panel_rect.centery)
            )
            self.screen.blit(empty_surface, empty_rect)

    # ==================== ОБРАБОТКА СОБЫТИЙ ====================

    def handle_login_events(self, events):
        """Обработка событий на экране логина"""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.login_player()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False

            # Проверка клика по кнопке входа
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                enter_btn_rect = pygame.Rect(
                    SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50,
                    200, 60
                )
                if enter_btn_rect.collidepoint(mouse_pos):
                    self.login_player()

        # Обработка поля ввода
        if self.login_input:
            self.login_input.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )

            for event in events:
                self.login_input.handle_event(event)

    def handle_game_events(self, events):
        """Обработка событий на игровом экране"""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    self.show_stats()
                elif event.key == pygame.K_l:
                    self.show_leaderboard()
                elif event.key == pygame.K_ESCAPE:
                    self.exit_game()

            elif event.type == pygame.USEREVENT:
                pygame.time.set_timer(pygame.USEREVENT, 0)
                self.reset_game()

        # Обработка кнопок
        for btn in self.game_buttons + self.control_buttons + self.nav_buttons:
            btn.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )

        for event in events:
            for btn in self.game_buttons + self.control_buttons + self.nav_buttons:
                btn.handle_event(event)

    def handle_stats_events(self, events):
        """Обработка событий на экране статистики"""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_t]:
                    self.back_to_game()
                elif event.key == pygame.K_l:
                    self.show_leaderboard()

            # Обработка кнопки возврата
            if self.back_button:
                self.back_button.handle_event(
                    pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
                )
                self.back_button.handle_event(event)

    def handle_leaderboard_events(self, events):
        """Обработка событий на экране таблицы лидеров"""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_l]:
                    self.back_to_game()
                elif event.key == pygame.K_t:
                    self.show_stats()

            # Обработка кнопок
            for btn in self.leaderboard_buttons + ([self.back_button] if self.back_button else []):
                btn.handle_event(
                    pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
                )

            for event in events:
                for btn in self.leaderboard_buttons + ([self.back_button] if self.back_button else []):
                    btn.handle_event(event)

    def handle_resize(self, event):
        """Обработка изменения размера окна"""
        if event.w >= MIN_WIDTH and event.h >= MIN_HEIGHT:
            self.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            self.update_scale()

    # ==================== ИГРОВОЙ ЦИКЛ ====================

    def run(self):
        """Основной игровой цикл"""
        print("Игра запущена! Нажмите Ctrl+C для выхода.")

        while self.running:
            # Получение событий
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.VIDEORESIZE:
                    self.handle_resize(event)

            # Обработка событий в зависимости от состояния
            if self.state == STATE_LOGIN:
                self.handle_login_events(events)
                self.draw_login_screen()

            elif self.state == STATE_GAME:
                self.handle_game_events(events)
                self.draw_game_screen()

            elif self.state == STATE_STATS:
                self.handle_stats_events(events)
                self.draw_stats_screen()

            elif self.state == STATE_LEADERBOARD:
                self.handle_leaderboard_events(events)
                self.draw_leaderboard_screen()

            # Ограничение FPS
            self.clock.tick(FPS)

        # Сохранение данных при выходе
        if self.player_name:
            self.data_manager.save_data()

        # Завершение работы PyGame
        pygame.quit()
        sys.exit(0)


# ==================== ТОЧКА ВХОДА ====================

def main():
    """Точка входа в приложение"""
    print("=" * 60)
    print("КАМЕНЬ, БУМАГА, НОЖНИЦЫ 🏆")
    print("=" * 60)
    print(f"PyGame версия: {pygame.version.ver}")
    print(f"NumPy доступен: {'Да' if NUMPY_AVAILABLE else 'Нет'}")
    print("=" * 60)
    print("\nУправление:")
    print("  - Выберите камень, бумагу или ножницы мышью")
    print("  - T - статистика, L - таблица лидеров")
    print("  - ESC - выход")
    print("  - Первым до 5 побед выигрывает!")
    print("=" * 60)

    try:
        game = RockPaperScissorsGame()
        game.run()
    except KeyboardInterrupt:
        print("\nИгра прервана пользователем")
        pygame.quit()
        sys.exit(0)
    except Exception as e:
        print(f"\nОшибка: {e}")
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
