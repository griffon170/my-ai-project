#!/usr/bin/env python3
"""
Камень, Ножницы, Бумага - v3.0 С ТЕМАМИ ОФОРМЛЕНИЯ! 🎨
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

# ==================== ТЕМЫ ОФОРМЛЕНИЯ ====================

# Базовая тема (Dark Mode)
THEME_DARK = {
    'name': 'Dark Mode',
    'description': 'Классический темный интерфейс',
    'bg': (20, 20, 30),
    'surface': (35, 38, 50),
    'primary': (99, 102, 241),
    'primary_hover': (120, 124, 255),
    'win': (34, 197, 94),
    'loss': (239, 68, 68),
    'draw': (251, 191, 36),
    'text': (255, 255, 255),
    'text_secondary': (156, 163, 175),
    'input_bg': (46, 49, 58),
    'input_border': (99, 102, 241),
    'input_error': (239, 68, 68),
    'button': (99, 102, 241),
    'button_hover': (120, 124, 255),
    'success': (34, 197, 94),
    'panel': (30, 32, 40),
    'border': (55, 58, 70),
    'gold': (255, 215, 0),
    'silver': (192, 192, 192),
    'bronze': (205, 127, 50),
    'highlight': (99, 102, 241)
}

# Неоновая тема
THEME_NEON = {
    'name': 'Неоновая',
    'description': 'Яркие неоновые цвета на темном фоне',
    'bg': (10, 10, 20),
    'surface': (15, 15, 30),
    'primary': (0, 255, 255),
    'primary_hover': (0, 200, 200),
    'win': (0, 255, 100),
    'loss': (255, 0, 80),
    'draw': (255, 255, 0),
    'text': (255, 255, 255),
    'text_secondary': (150, 150, 200),
    'input_bg': (20, 20, 40),
    'input_border': (0, 255, 255),
    'input_error': (255, 0, 80),
    'button': (0, 255, 255),
    'button_hover': (0, 200, 200),
    'success': (0, 255, 100),
    'panel': (20, 20, 40),
    'border': (0, 255, 255),
    'gold': (255, 215, 0),
    'silver': (192, 192, 255),
    'bronze': (255, 127, 80),
    'highlight': (0, 255, 200)
}

# Ретро тема
THEME_RETRO = {
    'name': 'Ретро',
    'description': 'Классические 8-битные цвета',
    'bg': (41, 33, 24),
    'surface': (61, 49, 36),
    'primary': (255, 204, 0),
    'primary_hover': (255, 238, 51),
    'win': (0, 255, 0),
    'loss': (255, 0, 0),
    'draw': (255, 255, 0),
    'text': (255, 255, 255),
    'text_secondary': (180, 160, 140),
    'input_bg': (51, 43, 34),
    'input_border': (255, 204, 0),
    'input_error': (255, 0, 0),
    'button': (255, 204, 0),
    'button_hover': (255, 238, 51),
    'success': (0, 255, 0),
    'panel': (51, 43, 34),
    'border': (139, 69, 19),
    'gold': (255, 215, 0),
    'silver': (192, 192, 192),
    'bronze': (205, 127, 50),
    'highlight': (255, 204, 0)
}

# Минимализм тема
THEME_MINIMAL = {
    'name': 'Минимализм',
    'description': 'Чистый и простой дизайн',
    'bg': (250, 250, 250),
    'surface': (255, 255, 255),
    'primary': (0, 0, 0),
    'primary_hover': (50, 50, 50),
    'win': (76, 175, 80),
    'loss': (244, 67, 54),
    'draw': (255, 193, 7),
    'text': (0, 0, 0),
    'text_secondary': (100, 100, 100),
    'input_bg': (245, 245, 245),
    'input_border': (0, 0, 0),
    'input_error': (244, 67, 54),
    'button': (0, 0, 0),
    'button_hover': (50, 50, 50),
    'success': (76, 175, 80),
    'panel': (255, 255, 255),
    'border': (200, 200, 200),
    'gold': (255, 193, 7),
    'silver': (150, 150, 150),
    'bronze': (184, 115, 51),
    'highlight': (0, 0, 0)
}

# Киберпанк тема
THEME_CYBERPUNK = {
    'name': 'Киберпанк',
    'description': 'Яркие флуоресцентные цвета',
    'bg': (15, 15, 25),
    'surface': (25, 25, 40),
    'primary': (255, 0, 128),
    'primary_hover': (255, 50, 150),
    'win': (0, 255, 128),
    'loss': (255, 0, 64),
    'draw': (255, 255, 64),
    'text': (255, 255, 255),
    'text_secondary': (128, 128, 150),
    'input_bg': (20, 20, 35),
    'input_border': (255, 0, 128),
    'input_error': (255, 0, 64),
    'button': (255, 0, 128),
    'button_hover': (255, 50, 150),
    'success': (0, 255, 128),
    'panel': (20, 20, 35),
    'border': (255, 0, 128),
    'gold': (255, 215, 64),
    'silver': (192, 192, 128),
    'bronze': (255, 127, 64),
    'highlight': (255, 0, 128)
}

# Природа тема
THEME_NATURE = {
    'name': 'Природа',
    'description': 'Приятные природные оттенки',
    'bg': (44, 62, 80),
    'surface': (69, 90, 100),
    'primary': (72, 187, 120),
    'primary_hover': (72, 207, 140),
    'win': (46, 204, 113),
    'loss': (231, 76, 60),
    'draw': (241, 196, 15),
    'text': (236, 240, 241),
    'text_secondary': (148, 163, 184),
    'input_bg': (44, 62, 80),
    'input_border': (72, 187, 120),
    'input_error': (231, 76, 60),
    'button': (72, 187, 120),
    'button_hover': (72, 207, 140),
    'success': (46, 204, 113),
    'panel': (52, 73, 94),
    'border': (62, 80, 100),
    'gold': (241, 196, 15),
    'silver': (169, 169, 169),
    'bronze': (184, 115, 51),
    'highlight': (72, 187, 120)
}

# Список всех тем
THEMES = {
    'dark': THEME_DARK,
    'neon': THEME_NEON,
    'retro': THEME_RETRO,
    'minimal': THEME_MINIMAL,
    'cyberpunk': THEME_CYBERPUNK,
    'nature': THEME_NATURE
}

# ==================== КОНСТАНТЫ ====================

# Размеры экрана
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
MIN_WIDTH = 800
MIN_HEIGHT = 600
FPS = 60

# Игровые константы
WINNING_SCORE = 5
ANIMATION_DURATION = 1000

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
STATE_SETTINGS = 'settings'

# Режимы сортировки таблицы лидеров
SORT_BY_WINS = 'wins'
SORT_BY_WIN_RATE = 'win_rate'
SORT_BY_GAMES = 'games'
SORT_OPTIONS = {
    SORT_BY_WINS: 'По победам',
    SORT_BY_WIN_RATE: 'По проценту',
    SORT_BY_GAMES: 'По играм'
}

# ==================== МЕНЕДЖЕР ТЕМ ====================

class ThemeManager:
    """Управление темами оформления"""

    def __init__(self):
        self.current_theme = 'dark'
        self.settings_file = 'settings.json'
        self.load_settings()

    def load_settings(self):
        """Загрузка настроек из файла"""
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    settings = json.load(f)
                    self.current_theme = settings.get('theme', 'dark')
            except (json.JSONDecodeError, IOError):
                pass

    def save_settings(self):
        """Сохранение настроек в файл"""
        settings = {'theme': self.current_theme}
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings, f, ensure_ascii=False, indent=2)
        except IOError:
            pass

    def get_theme(self):
        """Получение текущей темы"""
        return THEMES[self.current_theme]

    def set_theme(self, theme_name):
        """Установка темы"""
        if theme_name in THEMES:
            self.current_theme = theme_name
            self.save_settings()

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
            players_data = [p for p in players_data if p['total_games'] >= 5]
            players_data.sort(key=lambda x: (-x['win_rate'], -x['wins'], -x['total_games']))
        elif sort_by == SORT_BY_GAMES:
            players_data.sort(key=lambda x: (-x['total_games'], -x['wins'], -x['win_rate']))

        return players_data[:limit]

# ==================== МЕНЕДЖЕР ЗВУКОВ ====================

class SoundManager:
    """Управление звуковыми эффектами"""

    def __init__(self):
        self.enabled = NUMPY_AVAILABLE
        self.sounds = {}
        self.sound_enabled = True

        if self.enabled:
            self._create_sounds()

    def _create_sounds(self):
        """Создание звуковых эффектов"""
        try:
            self.sounds['win'] = self._create_tone_sequence([523.25, 659.25, 783.99, 1046.50], 0.15)
            self.sounds['loss'] = self._create_tone_sequence([392.00, 349.23, 329.63, 293.66], 0.2)
            self.sounds['draw'] = self._create_tone(440.0, 0.15)
            self.sounds['click'] = self._create_tone(880.0, 0.05, volume=0.3)
            self.sounds['theme'] = self._create_tone_sequence([440.0, 554.37, 659.25], 0.1)
            print("Звуковые эффекты успешно созданы")
        except Exception as e:
            print(f"Ошибка создания звуков: {e}")
            self.enabled = False

    def _create_tone(self, frequency, duration, volume=0.5):
        if not NUMPY_AVAILABLE:
            return None

        import numpy as np
        sample_rate = 22050
        t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
        wave = np.sin(2 * np.pi * frequency * t) * volume
        decay = np.linspace(1, 0, len(wave))
        wave = wave * decay
        wave = (wave * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.sndarray.make_sound(stereo_wave)

    def _create_tone_sequence(self, frequencies, duration):
        if not frequencies or not NUMPY_AVAILABLE:
            return None

        import numpy as np
        sample_rate = 22050
        samples_per_tone = int(sample_rate * duration / len(frequencies))
        wave_sequence = np.array([], dtype=np.float32)

        for freq in frequencies:
            t = np.linspace(0, duration / len(frequencies), samples_per_tone, endpoint=False)
            wave = np.sin(2 * np.pi * freq * t) * 0.5
            decay = np.linspace(1, 0, len(wave))
            wave = wave * decay
            wave_sequence = np.concatenate([wave_sequence, wave])

        wave_sequence = (wave_sequence * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave_sequence, wave_sequence))
        return pygame.sndarray.make_sound(stereo_wave)

    def play(self, sound_name):
        if self.enabled and self.sound_enabled and sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except Exception as e:
                print(f"Ошибка воспроизведения звука: {e}")

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        return self.sound_enabled

# ==================== UI КОМПОНЕНТЫ ====================

class Button:
    """Кнопка с адаптивным размером"""

    def __init__(self, x, y, width, height, text, callback, font_size=28):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.font_size = font_size
        self.hovered = False
        self.pressed = False
        self.animation_offset = 0

    def update_surface(self, theme):
        self.font = pygame.font.Font(None, self.font_size)
        y_offset = self.animation_offset if self.pressed else 0
        self.text_surface = self.font.render(self.text, True, theme['text'])
        self.text_rect = self.text_surface.get_rect(
            center=(self.rect.centerx, self.rect.centery + y_offset)
        )

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.hovered:
                self.pressed = True
                self.animation_offset = 2
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.pressed and self.hovered:
                self.pressed = False
                self.animation_offset = 0
                if self.callback:
                    self.callback()

    def draw(self, surface, theme):
        button_color = theme['button_hover'] if self.hovered else theme['button']
        if self.pressed:
            button_color = tuple(max(0, c - 20) for c in button_color)

        pygame.draw.rect(surface, button_color, self.rect, border_radius=8)
        pygame.draw.rect(surface, theme['border'], self.rect, 2, border_radius=8)

        self.update_surface(theme)
        surface.blit(self.text_surface, self.text_rect)

class InputField:
    """Поле ввода с валидацией"""

    def __init__(self, x, y, width, height, placeholder="", max_length=20, font_size=28):
        self.rect = pygame.Rect(x, y, width, height)
        self.placeholder = placeholder
        self.max_length = max_length
        self.text = ""
        self.focused = False
        self.font_size = font_size
        self.error_message = ""
        self.valid = True

    def update_surface(self, theme):
        self.font = pygame.font.Font(None, self.font_size)
        self.placeholder_font = pygame.font.Font(None, int(self.font_size * 0.9))

        if self.text:
            self.text_surface = self.font.render(self.text, True, theme['text'])
        else:
            self.text_surface = self.placeholder_font.render(
                self.placeholder, True, theme['text_secondary']
            )

        self.text_rect = self.text_surface.get_rect(
            centery=self.rect.centery, left=self.rect.x + 12
        )

    def handle_event(self, event):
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

    def validate(self):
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

    def draw(self, surface, theme):
        pygame.draw.rect(surface, theme['input_bg'], self.rect, border_radius=6)

        border_color = theme['input_error'] if not self.valid else (
            theme['input_border'] if self.focused else theme['border']
        )
        pygame.draw.rect(surface, border_color, self.rect, 2, border_radius=6)

        self.update_surface(theme)
        surface.blit(self.text_surface, self.text_rect)

        if self.focused and self.text:
            cursor_x = self.text_rect.right + 5
            pygame.draw.line(
                surface, theme['text'],
                (cursor_x, self.rect.y + 8),
                (cursor_x, self.rect.y + self.rect.height - 8),
                2
            )

        if self.error_message:
            error_surface = self.placeholder_font.render(
                self.error_message, True, theme['input_error']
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
        pygame.display.set_caption("КАМЕНЬ, БУМАГА, НОЖНИЦЫ 🎨")

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.scale_x = 1.0
        self.scale_y = 1.0
        self.update_scale()

        self.theme_manager = ThemeManager()
        self.data_manager = GameDataManager()
        self.sound_manager = SoundManager()

        self.state = STATE_LOGIN
        self.player_name = ""
        self.player_score = 0
        self.ai_score = 0
        self.last_moves = []
        self.current_session_moves = []
        self.round_result = None
        self.round_result_start_time = 0
        self.leaderboard_sort_mode = SORT_BY_WINS

        self.login_input = None
        self.game_buttons = []
        self.control_buttons = []
        self.nav_buttons = []
        self.back_button = None
        self.leaderboard_buttons = []
        self.settings_buttons = []
        self.theme_buttons = []

        self.setup_login_ui()

    def get_theme(self):
        return self.theme_manager.get_theme()

    def update_scale(self):
        current_width, current_height = self.screen.get_size()
        self.scale_x = current_width / SCREEN_WIDTH
        self.scale_y = current_height / SCREEN_HEIGHT

    def scale_rect(self, x, y, width, height):
        return (
            int(x * self.scale_x),
            int(y * self.scale_y),
            int(width * self.scale_x),
            int(height * self.scale_y)
        )

    # ==================== UI НАСТРОЙКИ ====================

    def setup_login_ui(self):
        input_rect = self.scale_rect(SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 - 50, 400, 50)
        self.login_input = InputField(
            input_rect[0], input_rect[1], input_rect[2], input_rect[3],
            placeholder="Введите имя игрока", max_length=20
        )

    def setup_game_ui(self):
        self.game_buttons = []
        self.control_buttons = []
        self.nav_buttons = []
        theme = self.get_theme()

        button_width = 220
        button_height = 120
        button_spacing = 30
        total_width = button_width * 3 + button_spacing * 2
        start_x = (SCREEN_WIDTH - total_width) // 2
        button_y = SCREEN_HEIGHT // 2 - button_height // 2

        for i, (choice_key, choice_data) in enumerate(CHOICES.items()):
            x = start_x + i * (button_width + button_spacing)
            btn = Button(x, button_y, button_width, button_height,
                        f"{choice_data['emoji']}\n{choice_data['name']}",
                        lambda c=choice_key: self.player_move(c), font_size=32)
            self.game_buttons.append(btn)

        control_width = 150
        control_height = 50
        control_y = SCREEN_HEIGHT - 80

        reset_btn = Button(SCREEN_WIDTH // 2 - control_width - 20, control_y,
                        control_width, control_height, "СБРОС", self.reset_game, font_size=24)
        exit_btn = Button(SCREEN_WIDTH // 2 + 20, control_y,
                       control_width, control_height, "ВЫХОД", self.exit_game, font_size=24)
        self.control_buttons = [reset_btn, exit_btn]

        stats_btn = Button(20, SCREEN_HEIGHT - 80, 120, 50,
                        "СТАТИСТИКА", self.show_stats, font_size=20)
        leaderboard_btn = Button(150, SCREEN_HEIGHT - 80, 150, 50,
                               "🏆 ЛИДЕРЫ", self.show_leaderboard, font_size=20)
        settings_btn = Button(310, SCREEN_HEIGHT - 80, 150, 50,
                           "⚙ НАСТРОЙКИ", self.show_settings, font_size=20)

        self.nav_buttons = [stats_btn, leaderboard_btn, settings_btn]

    def setup_stats_ui(self):
        self.back_button = Button(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80,
                               200, 50, "НАЗАД (ESC)", self.back_to_game, font_size=24)

    def setup_leaderboard_ui(self):
        self.leaderboard_buttons = []
        button_width = 180
        button_height = 40
        button_spacing = 10
        start_x = SCREEN_WIDTH // 2 - (button_width * 3 + button_spacing * 2) // 2

        for i, (sort_mode, label) in enumerate(SORT_OPTIONS.items()):
            x = start_x + i * (button_width + button_spacing)
            btn = Button(x, 100, button_width, button_height, label,
                       lambda m=sort_mode: self.change_leaderboard_sort(m), font_size=20)
            self.leaderboard_buttons.append(btn)

        self.back_button = Button(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80,
                               200, 50, "НАЗАД (ESC)", self.back_to_game, font_size=24)

    def setup_settings_ui(self):
        self.settings_buttons = []
        self.theme_buttons = []
        theme = self.get_theme()

        button_width = 180
        button_height = 50
        button_spacing = 15
        start_x = SCREEN_WIDTH // 2 - (button_width * 3 + button_spacing * 2) // 2
        start_y = 150

        theme_names = list(THEMES.keys())
        for i, theme_name in enumerate(theme_names):
            theme_data = THEMES[theme_name]
            x = start_x + (i % 3) * (button_width + button_spacing)
            y = start_y + (i // 3) * (button_height + button_spacing)
            is_current = theme_name == self.theme_manager.current_theme
            btn = Button(x, y, button_width, button_height,
                        f"{'✓ ' if is_current else ''}{theme_data['name']}",
                        lambda t=theme_name: self.change_theme(t), font_size=20)
            self.theme_buttons.append(btn)

        sound_button_width = 200
        sound_btn = Button(SCREEN_WIDTH // 2 - sound_button_width // 2, SCREEN_HEIGHT - 150,
                         sound_button_width, 50,
                         f"ЗВУК: {'ВКЛ' if self.sound_manager.sound_enabled else 'ВЫКЛ'}",
                         self.toggle_sound, font_size=22)
        self.settings_buttons.append(sound_btn)

        self.back_button = Button(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80,
                               200, 50, "НАЗАД (ESC)", self.back_to_game, font_size=24)

    # ==================== ИГРОВАЯ ЛОГИКА ====================

    def player_move(self, player_choice):
        if self.player_score >= WINNING_SCORE or self.ai_score >= WINNING_SCORE:
            return

        ai_choice = random.choice(list(CHOICES.keys()))
        result = self.determine_winner(player_choice, ai_choice)

        self.data_manager.update_player_stats(self.player_name, player_choice, result, ai_choice)

        if result == 'win':
            self.player_score += 1
            self.sound_manager.play('win')
        elif result == 'loss':
            self.ai_score += 1
            self.sound_manager.play('loss')
        else:
            self.sound_manager.play('draw')

        move_data = {'player': player_choice, 'ai': ai_choice, 'result': result}
        self.last_moves = [move_data]
        self.current_session_moves.append(move_data)
        self.round_result = result
        self.round_result_start_time = pygame.time.get_ticks()

        if self.player_score >= WINNING_SCORE or self.ai_score >= WINNING_SCORE:
            self.data_manager.save_session(self.player_name, self.player_score,
                                       self.ai_score, self.current_session_moves)
            pygame.time.set_timer(pygame.USEREVENT, 2000)

    def determine_winner(self, player_choice, ai_choice):
        if player_choice == ai_choice:
            return 'draw'
        return 'win' if CHOICES[player_choice]['beats'] == ai_choice else 'loss'

    def reset_game(self):
        self.sound_manager.play('click')
        self.player_score = 0
        self.ai_score = 0
        self.last_moves = []
        self.current_session_moves = []
        self.round_result = None

    def exit_game(self):
        self.sound_manager.play('click')
        self.running = False

    def back_to_game(self):
        self.sound_manager.play('click')
        self.state = STATE_GAME
        self.setup_game_ui()

    def show_stats(self):
        self.sound_manager.play('click')
        self.state = STATE_STATS
        self.setup_stats_ui()

    def show_leaderboard(self):
        self.sound_manager.play('click')
        self.state = STATE_LEADERBOARD
        self.setup_leaderboard_ui()

    def show_settings(self):
        self.sound_manager.play('click')
        self.state = STATE_SETTINGS
        self.setup_settings_ui()

    def change_theme(self, theme_name):
        self.theme_manager.set_theme(theme_name)
        self.sound_manager.play('theme')
        self.setup_settings_ui()

    def toggle_sound(self):
        self.sound_manager.toggle_sound()
        self.sound_manager.play('click')
        self.setup_settings_ui()

    def change_leaderboard_sort(self, sort_mode):
        self.sound_manager.play('click')
        self.leaderboard_sort_mode = sort_mode

    def login_player(self):
        if self.login_input and self.login_input.validate():
            self.player_name = self.login_input.text.upper()
            self.state = STATE_GAME
            self.setup_game_ui()
            self.sound_manager.play('click')

    # ==================== ОТРИСОВКА ====================

    def draw_login_screen(self):
        theme = self.get_theme()
        self.screen.fill(theme['bg'])

        title_font = pygame.font.Font(None, 60)
        title_surface = title_font.render("ДОБРО ПОЖАЛОВАТЬ В ИГРУ!", True, theme['text'])
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        self.screen.blit(title_surface, title_rect)

        subtitle_font = pygame.font.Font(None, 36)
        subtitle_surface = subtitle_font.render(f"КАМЕНЬ, БУМАГА, НОЖНИЦЫ {theme['name']}",
                                             True, theme['text_secondary'])
        subtitle_rect = subtitle_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 60))
        self.screen.blit(subtitle_surface, subtitle_rect)

        if self.login_input:
            self.login_input.draw(self.screen, theme)

        enter_btn = Button(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50,
                         200, 60, "ВОЙТИ", self.login_player, font_size=28)
        enter_btn.update_surface(theme)
        enter_btn.draw(self.screen, theme)

        info_font = pygame.font.Font(None, 28)
        info_surface = info_font.render("Нажмите Enter для входа", True, theme['text_secondary'])
        info_rect = info_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
        self.screen.blit(info_surface, info_rect)

        pygame.display.flip()

    def draw_game_screen(self):
        theme = self.get_theme()
        self.screen.fill(theme['bg'])

        header_font = pygame.font.Font(None, 40)
        header_text = f"ИГРОК: {self.player_name}    СЧЕТ: {self.player_score} - {self.ai_score}"
        header_surface = header_font.render(header_text, True, theme['text'])
        header_rect = header_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(header_surface, header_rect)

        info_font = pygame.font.Font(None, 28)
        info_surface = info_font.render(f"Первый до 5 побед выигрывает! Тема: {theme['name']}",
                                       True, theme['text_secondary'])
        info_rect = info_surface.get_rect(center=(SCREEN_WIDTH // 2, 90))
        self.screen.blit(info_surface, info_rect)

        for btn in self.game_buttons:
            btn.draw(self.screen, theme)

        if self.last_moves and self.round_result:
            self.draw_round_result(theme)

        for btn in self.control_buttons + self.nav_buttons:
            btn.draw(self.screen, theme)

        pygame.display.flip()

    def draw_round_result(self, theme):
        move_data = self.last_moves[0]
        current_time = pygame.time.get_ticks()
        time_elapsed = current_time - self.round_result_start_time
        pulse = 1.0 + 0.15 * math.sin(time_elapsed / 200) if time_elapsed < ANIMATION_DURATION else 1.0

        player_emoji = CHOICES[move_data['player']]['emoji']
        ai_emoji = CHOICES[move_data['ai']]['emoji']
        player_name = CHOICES[move_data['player']]['name']
        ai_name = CHOICES[move_data['ai']]['name']

        result_colors = {'win': theme['win'], 'loss': theme['loss'], 'draw': theme['draw']}
        result_texts = {'win': "ПОБЕДА!", 'loss': "ПОРАЖЕНИЕ!", 'draw': "НИЧЬЯ!"}

        result_color = result_colors[move_data['result']]
        result_text = result_texts[move_data['result']]

        result_font = pygame.font.Font(None, int(60 * pulse))
        result_surface = result_font.render(result_text, True, result_color)
        result_rect = result_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(result_surface, result_rect)

        detail_font = pygame.font.Font(None, int(32 * pulse))
        detail_text = f"Вы: {player_emoji} {player_name}  vs  AI: {ai_emoji} {ai_name}"
        detail_surface = detail_font.render(detail_text, True, theme['text'])
        detail_rect = detail_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 160))
        self.screen.blit(detail_surface, detail_rect)

    def draw_stats_screen(self):
        theme = self.get_theme()
        self.screen.fill(theme['bg'])

        title_font = pygame.font.Font(None, 50)
        title_surface = title_font.render("СТАТИСТИКА", True, theme['text'])
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_surface, title_rect)

        player_stats = self.data_manager.get_player(self.player_name)

        panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 400, 100, 800, SCREEN_HEIGHT - 200)
        pygame.draw.rect(self.screen, theme['panel'], panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, theme['border'], panel_rect, 2, border_radius=12)

        self.draw_player_stats(player_stats, panel_rect, theme)

        if self.back_button:
            self.back_button.draw(self.screen, theme)

        pygame.display.flip()

    def draw_player_stats(self, stats, panel_rect, theme):
        font_large = pygame.font.Font(None, 36)
        font_medium = pygame.font.Font(None, 28)
        font_small = pygame.font.Font(None, 24)

        y_offset = panel_rect.y + 30
        line_height = 35

        stats_lines = [
            ("Игрок:", self.player_name, theme['text']),
            ("Всего игр:", str(stats['total_games']), theme['text']),
            ("Побед:", str(stats['wins']), theme['win']),
            ("Поражений:", str(stats['losses']), theme['loss']),
            ("Ничьих:", str(stats['draws']), theme['draw']),
            ("Процент побед:", f"{stats['win_rate']}%", theme['primary'])
        ]

        for label, value, color in stats_lines:
            label_surface = font_medium.render(label, True, theme['text_secondary'])
            value_surface = font_medium.render(value, True, color)
            self.screen.blit(label_surface, (panel_rect.x + 30, y_offset))
            self.screen.blit(value_surface, (panel_rect.x + 200, y_offset))
            y_offset += line_height

        y_offset += 20
        if stats['favorite_move']:
            favorite_data = CHOICES[stats['favorite_move']]
            favorite_text = f"Любимый ход: {favorite_data['emoji']} {favorite_data['name']}"
            favorite_surface = font_large.render(favorite_text, True, theme['primary'])
            self.screen.blit(favorite_surface, (panel_rect.x + 30, y_offset))
            y_offset += line_height + 10

        if stats['best_day']:
            best_day_text = f"Лучший день: {stats['best_day']} ({stats['best_day_wins']} побед)"
            best_day_surface = font_medium.render(best_day_text, True, theme['success'])
            self.screen.blit(best_day_surface, (panel_rect.x + 30, y_offset))
            y_offset += line_height + 20

        week_title = font_large.render("Еженедельная статистика:", True, theme['text'])
        self.screen.blit(week_title, (panel_rect.x + 30, y_offset))
        y_offset += line_height + 10

        days = list(DAYS_RUSSIAN.values())
        for i, day in enumerate(days):
            day_stats = stats['weekly_patterns'][day]
            day_surface = font_small.render(day, True, theme['text_secondary'])
            games_surface = font_small.render(f"{day_stats['games']} игр", True, theme['text'])
            wins_surface = font_small.render(f"{day_stats['wins']} побед", True,
                                           theme['win'] if day_stats['wins'] > 0 else theme['text'])
            self.screen.blit(day_surface, (panel_rect.x + 30, y_offset + i * 30))
            self.screen.blit(games_surface, (panel_rect.x + 200, y_offset + i * 30))
            self.screen.blit(wins_surface, (panel_rect.x + 350, y_offset + i * 30))

    def draw_leaderboard_screen(self):
        theme = self.get_theme()
        self.screen.fill(theme['bg'])

        title_font = pygame.font.Font(None, 50)
        title_surface = title_font.render("🏆 ТАБЛИЦА ЛИДЕРОВ", True, theme['text'])
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_surface, title_rect)

        for btn in self.leaderboard_buttons:
            btn.draw(self.screen, theme)

        leaderboard = self.data_manager.get_leaderboard(self.leaderboard_sort_mode, limit=10)

        panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 400, 160, 800, 450)
        pygame.draw.rect(self.screen, theme['panel'], panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, theme['border'], panel_rect, 2, border_radius=12)

        self.draw_leaderboard_table(leaderboard, panel_rect, theme)

        if self.back_button:
            self.back_button.draw(self.screen, theme)

        pygame.display.flip()

    def draw_leaderboard_table(self, leaderboard, panel_rect, theme):
        font_large = pygame.font.Font(None, 32)
        font_medium = pygame.font.Font(None, 28)
        font_small = pygame.font.Font(None, 24)

        y_offset = panel_rect.y + 20

        headers = ["#", "ИГРОК", "ПОБЕДЫ", "%", "ИГРЫ"]
        col_x = [panel_rect.x + 30, panel_rect.x + 80, panel_rect.x + 300, 
                panel_rect.x + 480, panel_rect.x + 620]

        for i, header in enumerate(headers):
            header_surface = font_small.render(header, True, theme['text_secondary'])
            self.screen.blit(header_surface, (col_x[i], y_offset))

        y_offset += 40

        for rank, player_data in enumerate(leaderboard, 1):
            if player_data['name'] == self.player_name:
                row_rect = pygame.Rect(panel_rect.x + 10, y_offset - 5,
                                     panel_rect.width - 20, 30)
                pygame.draw.rect(self.screen, theme['highlight'], row_rect, border_radius=5)

            if rank == 1:
                rank_color, rank_text = theme['gold'], "🥇"
            elif rank == 2:
                rank_color, rank_text = theme['silver'], "🥈"
            elif rank == 3:
                rank_color, rank_text = theme['bronze'], "🥉"
            else:
                rank_color, rank_text = theme['text_secondary'], str(rank)

            rank_surface = font_medium.render(rank_text, True, rank_color)
            name_surface = font_medium.render(player_data['name'], True, theme['text'])
            wins_surface = font_medium.render(str(player_data['wins']), True, theme['win'])
            win_rate_surface = font_medium.render(f"{player_data['win_rate']}%", True, theme['primary'])
            games_surface = font_medium.render(str(player_data['total_games']), True, theme['text'])

            self.screen.blit(rank_surface, (col_x[0], y_offset))
            self.screen.blit(name_surface, (col_x[1], y_offset))
            self.screen.blit(wins_surface, (col_x[2], y_offset))
            self.screen.blit(win_rate_surface, (col_x[3], y_offset))
            self.screen.blit(games_surface, (col_x[4], y_offset))
            y_offset += 35

        if not leaderboard:
            empty_text = "Пока нет игроков в рейтинге"
            empty_surface = font_medium.render(empty_text, True, theme['text_secondary'])
            empty_rect = empty_surface.get_rect(center=(panel_rect.centerx, panel_rect.centery))
            self.screen.blit(empty_surface, empty_rect)

    def draw_settings_screen(self):
        theme = self.get_theme()
        self.screen.fill(theme['bg'])

        title_font = pygame.font.Font(None, 50)
        title_surface = title_font.render("⚙ НАСТРОЙКИ", True, theme['text'])
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_surface, title_rect)

        current_theme_title = pygame.font.Font(None, 32)
        current_theme_surface = current_theme_title.render(
            f"Текущая тема: {theme['name']}", True, theme['primary'])
        current_theme_rect = current_theme_surface.get_rect(center=(SCREEN_WIDTH // 2, 110))
        self.screen.blit(current_theme_surface, current_theme_rect)

        theme_description = pygame.font.Font(None, 24)
        desc_surface = theme_description.render(f"Описание: {theme['description']}",
                                             True, theme['text_secondary'])
        desc_rect = desc_surface.get_rect(center=(SCREEN_WIDTH // 2, 140))
        self.screen.blit(desc_surface, desc_rect)

        for btn in self.theme_buttons + self.settings_buttons:
            btn.draw(self.screen, theme)

        if self.back_button:
            self.back_button.draw(self.screen, theme)

        pygame.display.flip()

    # ==================== ОБРАБОТКА СОБЫТИЙ ====================

    def handle_login_events(self, events):
        theme = self.get_theme()

        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.login_player()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                enter_btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50, 200, 60)
                if enter_btn_rect.collidepoint(event.pos):
                    self.login_player()

        if self.login_input:
            self.login_input.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )
            for event in events:
                self.login_input.handle_event(event)

    def handle_game_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    self.show_stats()
                elif event.key == pygame.K_l:
                    self.show_leaderboard()
                elif event.key == pygame.K_s:
                    self.show_settings()
                elif event.key == pygame.K_ESCAPE:
                    self.exit_game()
            elif event.type == pygame.USEREVENT:
                pygame.time.set_timer(pygame.USEREVENT, 0)
                self.reset_game()

        theme = self.get_theme()
        all_buttons = self.game_buttons + self.control_buttons + self.nav_buttons
        for btn in all_buttons:
            btn.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )

        for event in events:
            for btn in all_buttons:
                btn.handle_event(event)

    def handle_stats_events(self, events):
        theme = self.get_theme()

        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_t]:
                    self.back_to_game()
                elif event.key == pygame.K_l:
                    self.show_leaderboard()
                elif event.key == pygame.K_s:
                    self.show_settings()

        if self.back_button:
            self.back_button.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )
            self.back_button.handle_event(event)

    def handle_leaderboard_events(self, events):
        theme = self.get_theme()

        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_l]:
                    self.back_to_game()
                elif event.key == pygame.K_t:
                    self.show_stats()
                elif event.key == pygame.K_s:
                    self.show_settings()

        all_buttons = self.leaderboard_buttons + ([self.back_button] if self.back_button else [])
        for btn in all_buttons:
            btn.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )

        for event in events:
            for btn in all_buttons:
                btn.handle_event(event)

    def handle_settings_events(self, events):
        theme = self.get_theme()

        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_s]:
                    self.back_to_game()
                elif event.key == pygame.K_t:
                    self.show_stats()
                elif event.key == pygame.K_l:
                    self.show_leaderboard()

        all_buttons = self.theme_buttons + self.settings_buttons + ([self.back_button] if self.back_button else [])
        for btn in all_buttons:
            btn.handle_event(
                pygame.event.Event(pygame.MOUSEMOTION, {'pos': pygame.mouse.get_pos()})
            )

        for event in events:
            for btn in all_buttons:
                btn.handle_event(event)

    def handle_resize(self, event):
        if event.w >= MIN_WIDTH and event.h >= MIN_HEIGHT:
            self.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            self.update_scale()

    # ==================== ИГРОВОЙ ЦИКЛ ====================

    def run(self):
        print("Игра запущена! Нажмите Ctrl+C для выхода.")

        while self.running:
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.VIDEORESIZE:
                    self.handle_resize(event)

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
            elif self.state == STATE_SETTINGS:
                self.handle_settings_events(events)
                self.draw_settings_screen()

            self.clock.tick(FPS)

        if self.player_name:
            self.data_manager.save_data()

        pygame.quit()
        sys.exit(0)

# ==================== ТОЧКА ВХОДА ====================

def main():
    print("=" * 60)
    print("КАМЕНЬ, БУМАГА, НОЖНИЦЫ v3.0 🎨")
    print("=" * 60)
    print(f"PyGame версия: {pygame.version.ver}")
    print(f"NumPy доступен: {'Да' if NUMPY_AVAILABLE else 'Нет'}")
    print("=" * 60)
    print("\nУправление:")
    print("  - Выберите камень, бумагу или ножницы мышью")
    print("  - T - статистика, L - таблица лидеров, S - настройки")
    print("  - ESC - выход")
    print("  - Первым до 5 побед выигрывает!")
    print("  - Выберите тему оформления в настройках!")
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
