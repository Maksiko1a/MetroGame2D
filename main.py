import pygame  # Імпортуємо бібліотеку Pygame
import time  # Імпортуємо модуль для роботи з часом
from pygame import mixer

pygame.init()  # Ініціалізуємо Pygame

WIDTH, HEIGHT = 1200, 600                                                  # Встановлюємо розміри вікна
window = pygame.display.set_mode((WIDTH, HEIGHT))                         # Створюємо вікно з заданими розмірами
pygame.display.set_caption("Metro 2033 - Basic Scene")                    # Встановлюємо заголовок вікна
font = pygame.font.Font(None, 74)


# Завантаження фону для стартового екрану
start_background = pygame.image.load("metrofon.png").convert()
start_background = pygame.transform.scale(start_background, (WIDTH, HEIGHT))

# Додай змінну для поточного рівня
current_level = 1  # За замовчуванням рівень 1

#=======================================================================================================================
# Завантаження зображень (замініть шляхи на свої)
#=======================================================================================================================

background = pygame.image.load("fon.png").convert()                       # Завантажуємо зображення фону
background = pygame.transform.scale(background, (WIDTH, HEIGHT))          # Масштабуємо фон під розміри вікна

platform = pygame.image.load("platforma.png").convert_alpha()             # Завантажуємо зображення платформи з прозорістю
platform_rect = platform.get_rect()                                       # Отримуємо прямокутник (розміри) платформи
platform_rect.x = 0                                                       # Встановлюємо позицію платформи по осі X (початок вікна)
platform_rect.y = HEIGHT - platform_rect.height                           # Розташовуємо платформу внизу вікна

# Завантаження зображення автомата
avtomat_image = pygame.image.load("avtomat.png").convert_alpha()
object2_image = pygame.image.load("wearon2.png").convert_alpha()
object3_image = pygame.image.load("wearon3.png").convert_alpha()
object4_image = pygame.image.load("wearon4.png").convert_alpha()

bullet_image = pygame.image.load("patron.png").convert_alpha()
mutant_image = pygame.image.load("mutant.png").convert_alpha()
explosion_image = pygame.image.load("vibuh.png").convert_alpha()



background_level1 = pygame.image.load("fon.png")
background_level2 = pygame.image.load("level2.png")
background_level3 = pygame.image.load("level3.png")
background_level4 = pygame.image.load("level4.png")


background_level1 = pygame.transform.scale(background_level1, (WIDTH, HEIGHT))
background_level2 = pygame.transform.scale(background_level2, (WIDTH, HEIGHT))
background_level3 = pygame.transform.scale(background_level3, (WIDTH, HEIGHT))
background_level4 = pygame.transform.scale(background_level4, (WIDTH, HEIGHT))


bullet_image_1 = pygame.image.load("patron.png").convert_alpha()  # Для автомата
bullet_image_2 = pygame.image.load("patron2.png").convert_alpha()  # Для другої зброї
bullet_image_3 = pygame.image.load("patron3.png").convert_alpha()  # Для третьої зброї
bullet_image_4 = pygame.image.load("patron4.png").convert_alpha()  # Для четвертої зброї


weapon_settings = {
    "avtomat": {"x": -42, "y": -38, "scale": 12, "cooldown": 0.1, "bullet": bullet_image_1},
    "object2": {"x": -48, "y": -20, "scale": 2, "cooldown": 0.1, "bullet": bullet_image_2},
    "object3": {"x": -25, "y": -65, "scale": 2, "cooldown": 0.1, "bullet": bullet_image_3},
    "object4": {"x": -20, "y": -40, "scale": 3, "cooldown": 0.08, "bullet": bullet_image_4 }
}


# Зміщення для вибухів (можна легко змінити)
explosion_offsets = {
    1: {"x": -20, "y": -30},  
    2: {"x": -40, "y": -50},  
    3: {"x": 5, "y": -5},  
    4: {"x": 210, "y": -80}   
}


explosion_scales = {
    1: 1.2,  # Масштаб для рівня 1
    2: 1.2,  # Масштаб для рівня 2
    3: 1.4,  # Масштаб для рівня 3
    4: 2.0   # Масштаб для рівня 4
}


# Кількість попадань для знищення мутанта залежно від рівня
mutant_hit_requirements = {
    1: 50,
    2: 50,
    3: 50,
    4: 50
}


# Завантажуємо зображення вибухів для кожного рівня.
effect_images = {
    1: pygame.transform.scale(pygame.image.load("vibuh.png").convert_alpha(), (100, 100)),
    2: pygame.transform.scale(pygame.image.load("vibuh.png").convert_alpha(), (100, 100)),  # Рівні 1 та 2 однакові.
    3: pygame.transform.scale(pygame.image.load("vibuh2.png").convert_alpha(), (120, 120)),
    4: pygame.transform.scale(pygame.image.load("vibuh3.png").convert_alpha(), (140, 140))
}


# Додаємо зміщення для кожного мутанта залежно від рівня
mutant_spawn_offsets = {
    1: -350,  # Зрушення вниз на 30 пікселів для рівня 1
    2: -340,  # Зрушення вниз на 50 пікселів для рівня 2
    3: -310,  # Зрушення вниз на 70 пікселів для рівня 3
    4: -400   # Зрушення вниз на 90 пікселів для рівня 4
}


mutant_images = {
    1: pygame.transform.scale(pygame.image.load("mutant.png").convert_alpha(), (600, 600)),
    2: pygame.transform.scale(pygame.image.load("mutant2.png").convert_alpha(), (600, 600)),
    3: pygame.transform.scale(pygame.image.load("mutant3.png").convert_alpha(), (600, 600)),
    4: pygame.transform.scale(pygame.image.load("mutant4.png").convert_alpha(), (600, 660))
}

#=======================================================================================================================
# Підключаємо звуки меню та звуки вистрілів
#=======================================================================================================================



# Завантажуємо звук пострілу
gunshot_sound = pygame.mixer.Sound("odinochnyiy-vyistrel-vintovki-ar-15-nato-36126 (1) (mp3cut.net).mp3")

# Завантажуємо звуки пострілів для кожного рівня
gun_sounds = {
    1: pygame.mixer.Sound("odinochnyiy-vyistrel-vintovki-ar-15-nato-36126 (1) (mp3cut.net).mp3"),
    2: pygame.mixer.Sound("vystril.mp3"),
    3: pygame.mixer.Sound("lazernyiy-vyistrel (mp3cut.net).mp3"),
    4: pygame.mixer.Sound("dva-dlinnyih-vyistrela-iz-ognemeta (mp3cut (mp3cut.net).mp3")
}

# Ініціалізуємо модуль для звуку
mixer.init()

# Завантажуємо файл з музикою
mixer.music.load("John Murphy In The House - In A Heartbeat (mp3cut (mp3cut.net).mp3")

# Встановлюємо гучність (від 0.0 до 1.0)
mixer.music.set_volume(3.0)

def play_menu_music():
    mixer.music.play(-1)  # -1 означає, що музика гратиме в циклі

def stop_music():
    mixer.music.stop()

#=======================================================================================================================
# Клас табличик HP мутанта
#=======================================================================================================================

class HealthBar:
    def __init__(self, x, y, width, height, max_hp):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.max_hp = max_hp
        self.current_hp = max_hp
    
    def update(self, current_hp):
        self.current_hp = current_hp
    
    def draw(self, surface):
        # Малюємо чорний контур (рамку)
        border_thickness = 5  # Товщина чорного контуру

        # Малюємо чорний контур навколо смужки здоров'я
        pygame.draw.rect(surface, (0, 0, 0), 
                         (self.x - border_thickness, self.y - border_thickness, 
                          self.width + border_thickness * 2, self.height + border_thickness * 2))
        pygame.draw.rect(surface, (255, 0, 0), (self.x, self.y, self.width, self.height))
        green_width = int((self.current_hp / self.max_hp) * self.width)
        pygame.draw.rect(surface, (0, 255, 0), (self.x, self.y, green_width, self.height))
    
mutant_hp_bar = HealthBar(WIDTH - 400, HEIGHT - 530, 300, 50, 50)

#=======================================================================================================================
# Клас для об'єкта (універсальний для всіх об'єктів)
#=======================================================================================================================

class GameObject:
    def __init__(self, image, player, scale_factor=3, offset_x=30, offset_y=10):
        self.original_image = image
        self.image = pygame.transform.scale(image, (image.get_width() // scale_factor, image.get_height() // scale_factor))
        self.rect = self.image.get_rect()
        self.player = player
        self.visible = False  # Об'єкт не відображається з самого початку
        self.offset_x = offset_x
        self.offset_y = offset_y

    def update(self):
        if self.visible:
            # Позиціонування об'єкта в руках гравця зі зсувом
            self.rect.midbottom = (self.player.rect.midright[0] - self.offset_x, self.player.rect.midright[1] + self.offset_y)

    def draw(self, surface):
        if self.visible:
            surface.blit(self.image, self.rect)

    def shoot(self, bullets, sound, bullet_image, scale=12, offset_x=0, offset_y=0):
        if self.visible:  
            bullet_x = self.rect.right + offset_x
            bullet_y = self.rect.centery + offset_y
            bullets.append(Bullet(bullet_x, bullet_y, bullet_image, scale))
            sound.play()

    def set_scale(self, scale_factor):
        self.image = pygame.transform.scale(self.original_image, (self.original_image.get_width() // scale_factor, self.original_image.get_height() // scale_factor))
        self.rect = self.image.get_rect()

    def set_offset(self, offset_x, offset_y):
        self.offset_x = offset_x
        self.offset_y = offset_y


# Список для збереження вибухів
explosions = []

# Оновлена функція для вибуху




#=======================================================================================================================
# Клас для ворога (мутанта)
#=======================================================================================================================

class Mutant:
    def __init__(self, x, y, level):
        self.image = pygame.transform.scale(mutant_images[level], 
                                            (mutant_images[level].get_width() // 1.6, 
                                             mutant_images[level].get_height() // 1.6))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y + mutant_spawn_offsets[level]
        self.hit_count = 0
        self.explosions = []
        self.max_hp = mutant_hit_requirements[level]  # Додаємо максимальне HP мутанта

        # Встановлюємо швидкість залежно від рівня
        if level in [2, 3]:
            self.speed = 0.8  # Повільніше
        else:
            self.speed = 1.5  # Нормальна швидкість

    def update(self):
        self.rect.x -= self.speed  # Рух вліво

    def draw(self, surface):
        surface.blit(self.image, self.rect)
        current_time = time.time()

        # Видаляємо старі вибухи
        self.explosions = [exp for exp in self.explosions if len(exp) == 4 and current_time - exp[2] < 0.05]

        for explosion in self.explosions:
            x, y, t, effect = explosion
            surface.blit(effect, (x, y))


    def take_hit(self, bullet_x, bullet_y):
        self.hit_count += 1
        offset_x = -20
        offset_y = -30
        self.explosions.append((bullet_x + offset_x, bullet_y + offset_y, time.time()))
        if self.hit_count >= 50:
            self.rect.x = -1000

    def check_mutant_death():
        if mutant.hit_count >= 50:  # Якщо мутант убитий
            spawn_new_mutant()  # Створюємо нового мутанта


start_time = time.time()  # Оновлення таймера

explosion_image = pygame.transform.scale(explosion_image, (explosion_image.get_width() // 4, explosion_image.get_height() // 4))

        # Створюємо мутанта в кінці вікна
# Оновлення створення мутанта в залежності від рівня
current_level = 1  # Початковий рівень
mutant = Mutant(WIDTH - 330, HEIGHT - 75, current_level)

# Змінна для відстеження кількості переможених мутантів
mutants_defeated = 0




mutant_killed_count = 0  # Лічильник убитих мутантів

def spawn_new_mutant():
    global mutant, mutant_hp_bar, mutant_killed_count, current_level

    mutant_killed_count += 1
    print(f"Рівень: {current_level}, Кількість убитих мутантів: {mutant_killed_count}")

    

    mutant = Mutant(WIDTH - 330, HEIGHT - 75, current_level)
    mutant_hp_bar.update(mutant.max_hp)  # Тепер смужка здоров'я оновлюється правильно



    # Для інших рівнів
    if mutant_killed_count < 3:  # Створюємо мутанта максимум до третього
        print("Створюємо нового мутанта для рівня:", current_level)
        mutant = Mutant(WIDTH - 330, HEIGHT - 75, current_level)
        mutant_hp_bar.update(50)
    else:
        print("Третій мутант убитий. Завершуємо гру.")
        show_end_screen("Ти виграв!")





def check_mutant_death():
    if mutant.hit_count >= 50:
        print("Перевірка смерті мутанта...")
        spawn_new_mutant()
        


#=======================================================================================================================
# Клас для пулі
#=======================================================================================================================

# Змінні для контролю cooldown
last_shot_time = 0  # Час останнього пострілу
cooldown = 0.1  # Час між пострілами в секундах

# Змінна для зменшення розміру кулі
bullet_scale_factor = 10  # Збільшення цього значення зменшує розмір кулі

class Bullet:
    def __init__(self, x, y, image, scale=12):
        self.image = pygame.transform.scale(image, (image.get_width() // scale, image.get_height() // scale))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 15  # Швидкість кулі

    def update(self):
        self.rect.x += self.speed
        return self.rect.x > WIDTH

    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def collides_with(self, target):
        return self.rect.colliderect(target.rect)

# Список для збереження куль
bullets = []

#=======================================================================================================================
# Клас для гравця
#=======================================================================================================================

class Player:
    def __init__(self, x, y):
        self.original_image = pygame.image.load("miller.png").convert_alpha()
        self.image = pygame.transform.scale(self.original_image, (self.original_image.get_width() // 2.5, self.original_image.get_height() // 2.5))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y - self.rect.height + 20
        self.speed = 5
        self.jump_speed = 10
        self.gravity = 1
        self.velocity_y = 0
        self.is_jumping = False

    def move(self, dx):
        self.rect.x += dx
        # Обмеження руху персонажа в межах вікна
        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > WIDTH - self.rect.width:
            self.rect.x = WIDTH - self.rect.width


    def move(self, dx):
        self.rect.x += dx
        if self.rect.x < 0 - self.rect.width // 3.7:
            self.rect.x = 0 - self.rect.width // 3.7
        if self.rect.x > WIDTH - self.rect.width // 3.7:
            self.rect.x = WIDTH - self.rect.width // 3.7

    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.velocity_y = -self.jump_speed

    def apply_gravity(self):
        if self.is_jumping:
            self.velocity_y += self.gravity
            self.rect.y += self.velocity_y
            if self.rect.y >= platform_rect.y - self.rect.height + 20:
                self.rect.y = platform_rect.y - self.rect.height + 20
                self.is_jumping = False
                self.velocity_y = 0

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# Створюємо об'єкт гравця, розташовуючи його на початку платформи
player = Player(50, platform_rect.y)

# Створюємо об'єкт автомата, прив'язаний до гравця
avtomat = GameObject(avtomat_image, player)
object2 = GameObject(object2_image, player)
object3 = GameObject(object3_image, player)
object4 = GameObject(object4_image, player)

#=======================================================================================================================
# Створюємо стартове меню та кнопки до нього
#=======================================================================================================================

def show_start_screen():
    play_menu_music()  # Вмикаємо музику
    button_play = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 100, 190, 60)
    button_settings = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2, 400, 60)
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()
        
        window.blit(start_background, (0, 0))
        
        # Перевіряємо, чи наведена миша на кнопку "Грати"
        if button_play.collidepoint(mouse_pos):
            pygame.draw.rect(window, (0, 180, 0), button_play.inflate(10, 10))  # Збільшення кнопки
            if mouse_click[0]:
                pygame.draw.rect(window, (0, 150, 0), button_play.inflate(5, 5))  # Ефект натискання
        else:
            pygame.draw.rect(window, (0, 128, 0), button_play)
        
        # Перевіряємо, чи наведена миша на кнопку "Налаштування"
        if button_settings.collidepoint(mouse_pos):
            pygame.draw.rect(window, (50, 50, 250), button_settings.inflate(10, 10))  # Збільшення кнопки
            if mouse_click[0]:
                pygame.draw.rect(window, (50, 50, 220), button_settings.inflate(5, 5))  # Ефект натискання
        else:
            pygame.draw.rect(window, (50, 50, 200), button_settings)
        
        text_play = font.render("Грати", True, (255, 255, 255))
        text_settings = font.render("Налаштування", True, (255, 255, 255))
        
        window.blit(text_play, (WIDTH // 2 - 78, HEIGHT // 2 - 94))
        window.blit(text_settings, (WIDTH // 2 - 180, HEIGHT // 2 + 6))
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if button_play.collidepoint(event.pos):
                    show_level_selection()
                    return
                elif button_settings.collidepoint(event.pos):
                    show_settings_menu()
                    return



def show_settings_menu():
    button_volume_up = pygame.Rect(WIDTH // 4 - 75, HEIGHT // 2 - 30, 240, 60)
    button_volume_down = pygame.Rect(3 * WIDTH // 4 - 75, HEIGHT // 2 - 30, 215, 60)
    button_back = pygame.Rect(WIDTH // 2 - 75, HEIGHT - 100, 220, 65)
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()
        
        window.blit(start_background, (0, 0))
        
        def draw_button(button, color, hover_color, text, text_offset):
            if button.collidepoint(mouse_pos):
                pygame.draw.rect(window, hover_color, button.inflate(10, 10))  # Збільшення кнопки
                if mouse_click[0]:
                    pygame.draw.rect(window, color, button.inflate(5, 5))  # Ефект натискання
            else:
                pygame.draw.rect(window, color, button)
            window.blit(text, (button.x + text_offset[0], button.y + text_offset[1]))
        
        text_up = font.render("Гучніше", True, (255, 255, 255))
        text_down = font.render("Тихіше", True, (255, 255, 255))
        text_back = font.render("Назад", True, (255, 255, 255))
        
        draw_button(button_volume_up, (0, 200, 0), (0, 255, 0), text_up, (20, 10))
        draw_button(button_volume_down, (200, 0, 0), (255, 0, 0), text_down, (20, 10))
        draw_button(button_back, (50, 50, 200), (50, 50, 250), text_back, (30, 10))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if button_volume_up.collidepoint(event.pos):
                    current_volume = mixer.music.get_volume()
                    new_volume = min(1.0, current_volume + 0.1)  # Максимум 1.0
                    update_volume(new_volume)
                elif button_volume_down.collidepoint(event.pos):
                    current_volume = mixer.music.get_volume()
                    new_volume = max(0.0, current_volume - 0.1)  # Мінімум 0.0
                    update_volume(new_volume)
                elif button_back.collidepoint(event.pos):
                    show_start_screen()
                    return

#=======================================================================================================================
# Створюємо меню вибору рівнів
#=======================================================================================================================

def show_level_selection():
    level_buttons = [
        pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 150, 240, 60),
        pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 75, 240, 60),
        pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2, 240, 60),
        pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 75, 240, 60)
    ]
    level_texts = ["Рівень 1", "Рівень 2", "Рівень 3", "Рівень 4"]
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()
        
        window.blit(start_background, (0, 0))
        
        def draw_button(button, color, hover_color, text, text_offset):
            if button.collidepoint(mouse_pos):
                pygame.draw.rect(window, hover_color, button.inflate(10, 10))  # Збільшення кнопки
                if mouse_click[0]:
                    pygame.draw.rect(window, color, button.inflate(5, 5))  # Ефект натискання
            else:
                pygame.draw.rect(window, color, button)
            window.blit(text, (button.x + text_offset[0], button.y + text_offset[1]))
        
        for i, button in enumerate(level_buttons):
            text = font.render(level_texts[i], True, (255, 255, 255))
            draw_button(button, (0, 128, 0), (0, 180, 0), text, (20, 10))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for i, button in enumerate(level_buttons):
                    if button.collidepoint(event.pos):
                        reset_game(i + 1)  # Запускаємо відповідний рівень
                        return



#=======================================================================================================================
# Створюємо кнопки які появляються після виграшу або програшу
#=======================================================================================================================

def show_end_screen(message):
    global start_times, current_level  

    restart_rect = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2, 360, 60)
    start_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 + 80, 400, 60)
    next_level_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 + 160, 480, 60)  
    prev_level_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 - 80, 440, 60)  

    buttons = [
        (restart_rect, (0, 128, 0), (0, 180, 0), "Почати знову"),
        (start_rect, (200, 0, 0), (255, 0, 0), "Головне меню")
    ]

    if current_level < 4:
        buttons.append((next_level_rect, (0, 0, 200), (0, 0, 255), "Наступний рівень"))
    if current_level > 1:
        buttons.append((prev_level_rect, (150, 0, 150), (180, 0, 180), "Минулий рівень"))

    text_message = font.render(message, True, (255, 255, 255))

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()

        window.blit(background, (0, 0))
        window.blit(platform, platform_rect)
        player.draw(window)
        avtomat.draw(window)
        object2.draw(window)
        object3.draw(window)
        object4.draw(window)
        mutant.draw(window)

        for bullet in bullets:
            bullet.draw(window)

        window.blit(text_message, (WIDTH // 2 - 150, HEIGHT // 4))  

        for button, color, hover_color, text in buttons:
            text_rendered = font.render(text, True, (255, 255, 255))

            if button.collidepoint(mouse_pos):
                pygame.draw.rect(window, hover_color, button.inflate(10, 10))  
                if mouse_click[0]:
                    pygame.draw.rect(window, color, button.inflate(5, 5))  
            else:
                pygame.draw.rect(window, color, button)

            text_x = button.x + (button.width - text_rendered.get_width()) // 2
            text_y = button.y + (button.height - text_rendered.get_height()) // 2
            window.blit(text_rendered, (text_x, text_y))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for button, _, _, _ in buttons:
                    if button.collidepoint(event.pos):
                        if button == restart_rect:
                            reset_game(current_level)
                        elif button == start_rect:
                            show_start_screen()
                        elif button == next_level_rect and current_level < 4:
                            reset_game(current_level + 1)
                        elif button == prev_level_rect and current_level > 1:
                            reset_game(current_level - 1)
                        return  


def show_game_over():
    font = pygame.font.Font(None, 74)
    text = font.render("Ти програв", True, (255, 0, 0))
    window.blit(text, (WIDTH // 2 - 100, HEIGHT // 4))
    pygame.display.update()
    time.sleep(3)  # Пауза перед закриттям
    pygame.quit()
    exit()

# Змінні для паузи
paused = False
running = True
clock = pygame.time.Clock()



def pause_game():
    global paused, current_level
    paused = True
    restart_rect = pygame.Rect(WIDTH // 2 - 230, HEIGHT // 2 + 2, 440, 60)
    start_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 + 80, 400, 60)
    next_level_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 + 160, 480, 60)  # Додаємо третю кнопку
    prev_level_rect = pygame.Rect(WIDTH // 2 - 220, HEIGHT // 2 - 80, 440, 60)  # Кнопка "Минулий рівень"
    while paused:
        window.blit(background, (0, 0))
        window.blit(platform, platform_rect)
        player.draw(window)
        avtomat.draw(window)
        object2.draw(window)
        object3.draw(window)
        object4.draw(window)
        mutant.draw(window)
        mutant_hp_bar.draw(window)
        for bullet in bullets:
            bullet.draw(window)

        # Малюємо кнопки
        pygame.draw.rect(window, (0, 128, 0), restart_rect)
        pygame.draw.rect(window, (200, 0, 0), start_rect)
        text_restart = font.render("Продовжити гру", True, (255, 255, 255))
        text_start = font.render("Головне меню", True, (255, 255, 255))
        window.blit(text_restart, (WIDTH // 2 - 220, HEIGHT // 2 + 7))
        window.blit(text_start, (WIDTH // 2 - 200, HEIGHT // 2 + 86))

        # Відображаємо кнопку "Наступний рівень", якщо це не останній рівень
        if current_level < 4:
            pygame.draw.rect(window, (0, 0, 200), next_level_rect)
            text_next = font.render("Наступний рівень", True, (255, 255, 255))
            window.blit(text_next, (WIDTH // 2 - 200, HEIGHT // 2 + 167))

        # Відображаємо кнопку "Минулий рівень", якщо це не перший рівень
        if current_level > 1:
            pygame.draw.rect(window, (150, 0, 150), prev_level_rect)
            text_prev = font.render("Минулий рівень", True, (255, 255, 255))
            window.blit(text_prev, (WIDTH // 2 - 200, HEIGHT // 2 - 73))

        pygame.display.update()

        # Обробка подій
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if restart_rect.collidepoint(event.pos):
                    paused = False
                    return
                elif start_rect.collidepoint(event.pos):
                    show_start_screen()
                    paused = False
                    return
                elif next_level_rect.collidepoint(event.pos) and current_level < 4:
                    paused = False
                    reset_game(current_level + 1)  # Переходимо до наступного рівня
                    return
                elif prev_level_rect.collidepoint(event.pos) and current_level > 1:
                    paused = False
                    reset_game(current_level - 1)  # Повертаємося до попереднього рівня
                    return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    paused = False
                    return
                

#=======================================================================================================================
# Створюємо додаткові кнопки та функції
#=======================================================================================================================


def show_explosion(level, x, y):
    """Показує ефект вибуху, враховуючи масштаб і офсети для рівня"""
    explosion_image = effect_images.get(level, effect_images[1])  

    # Отримуємо масштаб для рівня (якщо немає, беремо 1.0)
    scale = explosion_scales.get(level, 1.0)

    # Масштабуємо ефект вибуху
    scaled_width = int(explosion_image.get_width() * scale)
    scaled_height = int(explosion_image.get_height() * scale)
    explosion_image = pygame.transform.scale(explosion_image, (scaled_width, scaled_height))

    # Враховуємо офсети для рівня
    offset = explosion_offsets.get(level, {"x": 0, "y": 0})  

    # Додаємо вибух у список
    explosions.append({
        "image": explosion_image, 
        "x": x + offset["x"], 
        "y": y + offset["y"], 
        "start_time": time.time()
    })

def update_volume(new_volume):
    mixer.music.set_volume(new_volume)
    for sound in gun_sounds.values():
        sound.set_volume(new_volume)


def reset_game(level):
    global current_level, background, start_time, mutant_killed_count, mutant  # Додаємо mutant_killed_count
    stop_music()  # Зупиняємо музику при вході в рівень
    current_level = level
    mutant_killed_count = 0  # Очищуємо лічильник убитих мутантів при старті рівня

    if current_level == 1:
        background = background_level1
    elif current_level == 2:
        background = background_level2
    elif current_level == 3:
        background = background_level3
    elif current_level == 4:
        background = background_level4

    # Скидаємо таймер
    start_time = time.time()

    # Інша логіка залишиться тією ж
    global player, mutant, bullets, avtomat, object2, object3, object4, mutant_hp_bar
    mutant_hp_bar.update(50)
    player = Player(50, platform_rect.y)
    mutant = Mutant(WIDTH - 330, HEIGHT - 75, current_level)
    bullets = []
    avtomat = GameObject(avtomat_image, player)
    object2 = GameObject(object2_image, player)
    object3 = GameObject(object3_image, player)
    object4 = GameObject(object4_image, player)
    avtomat.set_scale(6.5)
    avtomat.set_offset(75, 35)
    object2.set_scale(3)
    object2.set_offset(85, 60)
    object3.set_scale(3.5)
    object3.set_offset(70, 0)
    object4.set_scale(3.5)
    object4.set_offset(50, 70)



def update_explosions():             # Додаємо обробку вибухів у основному циклі гри
    current_time = time.time()
    for explosion in explosions[:]:  # Використовуємо копію списку, щоб безпечно видаляти елементи
        if current_time - explosion["start_time"] > 0.05:  # Вибух триває 0.1 секунди
            explosions.remove(explosion)
        else:
            window.blit(explosion["image"], (explosion["x"], explosion["y"]))


def draw_timer():
    elapsed_time = int(time.time() - start_time)  # Час у секундах
    timer_text = font.render(f"Час гри: {elapsed_time} сек", True, (255, 255, 255))
    window.blit(timer_text, (WIDTH // 2 - 160, 10))  # Розташування таймера


#=======================================================================================================================
# Запускаємо функції меню
#=======================================================================================================================

show_start_screen()  # Запускаємо головне меню

def restart_game():
    reset_game()

#=======================================================================================================================
# Створюємо основний цикл
#=======================================================================================================================

running = True                                                            # Змінна для основного циклу гри
clock = pygame.time.Clock()                                               # Об'єкт для контролю частоти кадрів
start_time = time.time()  # Час початку гри

while running:                                                            # Основний цикл гри
    clock.tick(60)                                                        # Обмежуємо гру до 60 кадрів на секунду
    for event in pygame.event.get():                                      # Обробка подій
        if event.type == pygame.QUIT:                                     # Якщо користувач закриває вікно
            running = False                                               # Завершуємо основний цикл гри
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                avtomat.visible = False                                   # Приховати автомат
                object2.visible = False                                   # Приховати об'єкт 2
                object3.visible = False                                   # Приховати об'єкт 3
                object4.visible = False                                   # Приховати об'єкт 4
            elif event.key == pygame.K_1 and current_level == 1:
                avtomat.visible = True   # Показати першу зброю
                object2.visible = False  # Приховати інші
                object3.visible = False
                object4.visible = False
            elif event.key == pygame.K_1 and current_level == 2:
                object2.visible = True
                avtomat.visible = False
                object3.visible = False
                object4.visible = False
            elif event.key == pygame.K_1 and current_level == 3:
                object3.visible = True
                avtomat.visible = False
                object2.visible = False
                object4.visible = False
            elif event.key == pygame.K_1 and current_level == 4:
                object4.visible = True
                avtomat.visible = False
                object2.visible = False
                object3.visible = False
            elif event.key == pygame.K_ESCAPE:
                pause_game()

        # Таймер оновлюється при кожному рендері
    elapsed_time = int(time.time() - start_time)
    draw_timer()  # Використовуємо оновлений таймер

    if not paused:
        mutant.take_hit = lambda bullet_x, bullet_y: (
            setattr(mutant, 'hit_count', mutant.hit_count + 1),
            mutant_hp_bar.update(50 - mutant.hit_count),
            mutant.explosions.append((bullet_x - 20, bullet_y - 30, time.time())),
            setattr(mutant, 'rect.x', -1000) if mutant.hit_count >= 50 else None
        )
    
    # Отримуємо поточний час
    current_time = time.time()  # Поточний час у секундах

    # Обробка натискань клавіш для руху персонажа вперед та назад
    keys = pygame.key.get_pressed()                                       # Отримуємо стан клавіш
    if keys[pygame.K_a]:
        player.move(-player.speed)                                        # Рух вліво
    if keys[pygame.K_d]:
        player.move(player.speed)   
    if keys[pygame.K_w]:
        player.jump()

    mutant.update()
    if mutant.rect.colliderect(player.rect):
        show_end_screen("Ти програв")
        continue

    current_time = time.time()
    if keys[pygame.K_SPACE]:
        current_time = time.time()
        for weapon, obj in weapon_settings.items():
            if eval(weapon).visible and current_time - last_shot_time > obj["cooldown"]:
                # Відтворюємо звук відповідно до рівня
                if current_level in gun_sounds:
                    gun_sounds[current_level].play()

                eval(weapon).shoot(bullets, gunshot_sound, obj["bullet"], 
                                scale=obj["scale"], 
                                offset_x=obj["x"], 
                                offset_y=obj["y"])
                last_shot_time = current_time

    # Оновлена перевірка смерті мутанта
    if mutant.hit_count >= mutant_hit_requirements[current_level]:
        show_end_screen("Ти виграв")

    player.apply_gravity()

    # Оновлення положення об'єктів
    avtomat.update()
    object2.update()
    object3.update()
    object4.update()

    bullets = [bullet for bullet in bullets if not bullet.update()]
    for bullet in bullets:
        # Виклик функції вибуху при попаданні кулі в мутанта
        if bullet.collides_with(mutant):
            bullets.remove(bullet)
            mutant.take_hit(bullet.rect.x, bullet.rect.y)
            show_explosion(current_level, bullet.rect.x, bullet.rect.y)  # Тепер вибух буде йти паралельно грі
            check_mutant_death()

            if mutant.hit_count >= 50:
                show_end_screen("Ти виграв")
                continue

    window.blit(background, (0, 0))                                       # Малюємо фон на позиції (0, 0)
    window.blit(platform, platform_rect)                                  # Малюємо платформу згідно з координатами platform_rect
    player.draw(window)                                                   # Малюємо персонажа
    avtomat.draw(window)                                                  # Малюємо автомат
    object2.draw(window)                                                  # Малюємо об'єкт 2
    object3.draw(window)                                                  # Малюємо об'єкт 3
    object4.draw(window)                                                  # Малюємо об'єкт 4
    mutant.draw(window)
    mutant_hp_bar.draw(window)
    draw_timer()  # Малюємо таймер

    # Малюємо всі кулі
    for bullet in bullets:
        bullet.draw(window)

    update_explosions()

    pygame.display.update()
