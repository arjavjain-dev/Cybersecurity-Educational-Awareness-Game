import pygame
import os

# Path to images folder
IMAGES_DIR = os.path.join(os.path.dirname(__file__), 'Images')

# Load typewriter sound effect
try:
    typewriter_sound = pygame.mixer.Sound("Text SOUND EFFECT.mp3")
    typewriter_sound.set_volume(0.3)  # Adjust volume as needed
except:
    typewriter_sound = None
    print("Warning: Could not load 'Text SOUND EFFECT.mp3'")

# Helper to load and scale character images
def load_character_image(filename, height=320):
    path = os.path.join(IMAGES_DIR, filename)
    img = pygame.image.load(path).convert_alpha()
    scale = height / img.get_height()
    width = int(img.get_width() * scale)
    return pygame.transform.smoothscale(img, (width, height))

# Define the slides for the cutscene
CUTSCENE_SLIDES = [
    {
        'bg_color': (30, 30, 60),
        'character': "San's.png",
        'name': 'Alex',
        'text': "Welcome to CyberSec Academy! I'm Alex. Let's learn how to stay safe online.",
    },
    {
        'bg_color': (16, 24, 32),
        'character': "San's Shrug.png",
        'name': 'Jamie',
        'text': "Watch out for phishing emails! Never click suspicious links or give out your password.",
    },
    {
        'bg_color': (40, 40, 80),
        'character': "San's pointing right.png",
        'name': 'Alex',
        'text': "Use strong passwords: mix upper/lowercase, numbers and symbols. Don't reuse passwords!",
    },
    {
        'bg_color': (30, 30, 60),
        'character': "San's Shrug.png",
        'name': 'Jamie',
        'text': "Be careful with downloads. Only install software from trusted sources to avoid malware.",
    },
    {
        'bg_color': (16, 24, 32),
        'character': "San's.png",
        'name': 'Alex',
        'text': "Keep your devices updated and use antivirus software for extra protection.",
    },
    {
        'bg_color': (40, 40, 80),
        'character': "San's pointing right.png",
        'name': 'Alex',
        'text': "Ready to test your skills? Let's start the game!",
    },
]


def draw_textbox(screen, rect, text, font, name=None, visible_chars=None):
    # Draw textbox background
    pygame.draw.rect(screen, (24, 24, 48), rect, border_radius=18)
    pygame.draw.rect(screen, (120, 255, 220), rect, 4, border_radius=18)
    # Draw character name
    if name:
        name_font = pygame.font.SysFont('arial', 28, bold=True)
        name_surf = name_font.render(name, True, (57,255,20))
        screen.blit(name_surf, (rect.x + 24, rect.y + 12))
    # Draw wrapped text up to visible_chars
    text_font = font
    if visible_chars is not None:
        text = text[:visible_chars]
    lines = []
    words = text.split(' ')
    line = ''
    for word in words:
        test = line + (' ' if line else '') + word
        if text_font.size(test)[0] < rect.width - 48:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    y = rect.y + 54
    for l in lines:
        surf = text_font.render(l, True, (255,255,255))
        screen.blit(surf, (rect.x + 24, y))
        y += text_font.get_height() + 4

def draw_button(screen, rect, text, font, color, text_color):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    label = font.render(text, True, text_color)
    label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)

def cutscene(screen):
    """
    Plays the cybersecurity tutorial cutscene as a slideshow.
    Returns when the player clicks 'Start Game'.
    Now with a typewriter text effect.
    """
    # Preload character images
    char_imgs = {}
    for slide in CUTSCENE_SLIDES:
        fname = slide['character']
        if fname not in char_imgs:
            char_imgs[fname] = load_character_image(fname)
    width, height = screen.get_size()
    font = pygame.font.SysFont('arial', 32)
    button_font = pygame.font.SysFont('arial', 32, bold=True)
    textbox_rect = pygame.Rect(60, height - 220, width - 120, 160)
    button_rect = pygame.Rect(width - 220, height - 100, 160, 56)
    prev_button_rect = pygame.Rect(60, height - 100, 160, 56)  # Previous button
    skip_button_rect = pygame.Rect(width - 240, 20, 220, 60)  # Skip button at top - made even bigger
    slide_idx = 0
    running = True
    while running:
        slide = CUTSCENE_SLIDES[slide_idx]
        screen.fill(slide['bg_color'])
        # Draw Skip button at top
        draw_button(screen, skip_button_rect, 'Skip Cutscene', button_font, (180, 60, 60), (255, 255, 255))
        # Draw character image (centered horizontally, higher up)
        char_img = char_imgs[slide['character']]
        char_x = (width - char_img.get_width()) // 2
        char_y = height - char_img.get_height() - 320  # Move up by 100px
        screen.blit(char_img, (char_x, char_y))
        # Move textbox up by 60px
        textbox_rect_up = pygame.Rect(textbox_rect.x, textbox_rect.y - 60, textbox_rect.width, textbox_rect.height)
        full_text = slide['text']
        visible_chars = 0
        typewriter_done = False
        btn_text = 'Start Game' if slide_idx == len(CUTSCENE_SLIDES) - 1 else 'Next'
        navigated = False  # Track if user navigated to previous/next
        # Typewriter animation loop
        while not typewriter_done:
            screen.fill(slide['bg_color'])
            draw_button(screen, skip_button_rect, 'Skip Cutscene', button_font, (180, 60, 60), (255, 255, 255))
            screen.blit(char_img, (char_x, char_y))
            draw_textbox(screen, textbox_rect_up, full_text, font, name=slide['name'], visible_chars=visible_chars)
            draw_button(screen, button_rect, btn_text, button_font, (70,130,180), (255,255,255))
            if slide_idx > 0:
                draw_button(screen, prev_button_rect, 'Previous', button_font, (70,130,180), (255,255,255))
            else:
                draw_button(screen, prev_button_rect, 'Previous', button_font, (100,100,100), (150,150,150))
            pygame.display.flip()
            # --- Fix: If typewriter is done, break immediately so click advances slide ---
            if visible_chars >= len(full_text):
                typewriter_done = True
            else:
                visible_chars += 2  # Speed up typewriter if needed
                pygame.time.wait(20)
        # Wait for user to click button to proceed (only if we didn't navigate to previous slide)
        if not navigated and typewriter_done and visible_chars >= len(full_text):
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return 'quit'
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if skip_button_rect.collidepoint(event.pos):
                            return 'start'  # Skip directly to game
                        elif button_rect.collidepoint(event.pos):
                            if slide_idx == len(CUTSCENE_SLIDES) - 1:
                                return 'start'
                            else:
                                slide_idx += 1
                                waiting = False
                        elif prev_button_rect.collidepoint(event.pos) and slide_idx > 0:
                            slide_idx -= 1
                            waiting = False
                screen.fill(slide['bg_color'])
                draw_button(screen, skip_button_rect, 'Skip Cutscene', button_font, (180, 60, 60), (255, 255, 255))
                screen.blit(char_img, (char_x, char_y))
                draw_textbox(screen, textbox_rect_up, full_text, font, name=slide['name'])
                draw_button(screen, button_rect, btn_text, button_font, (70,130,180), (255,255,255))
                if slide_idx > 0:
                    draw_button(screen, prev_button_rect, 'Previous', button_font, (70,130,180), (255,255,255))
                else:
                    draw_button(screen, prev_button_rect, 'Previous', button_font, (100,100,100), (150,150,150))
                pygame.display.flip()
                pygame.time.wait(20) 