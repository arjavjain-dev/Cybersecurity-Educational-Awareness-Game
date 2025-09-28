import pygame

def draw_button(screen, rect, text, font, color, text_color):
    pygame.draw.rect(screen, color, rect, border_radius=8)
    # Shrink font if text is too wide for the button
    max_width = rect.width - 20
    label = font.render(text, True, text_color)
    label_rect = label.get_rect(center=rect.center)
    if label_rect.width > max_width:
        # Use Arial as default font for shrinking
        shrink_font = pygame.font.SysFont('arial', max(14, font.get_height() - 4))
        label = shrink_font.render(text, True, text_color)
        label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)

def main_menu_screen(screen):
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    TEXT_COLOR = theme['TEXT_COLOR']
    font = pygame.font.SysFont('arial', 36)
    button_font = pygame.font.SysFont('arial', 28)
    # Stop any current music and play main menu audio
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Main.Menu.mp3')
        pygame.mixer.music.play(-1)  # Loop while menu is open
    except Exception as e:
        print(f'Audio error: {e}')
    buttons = [
        {'text': 'Start Game', 'key': 'start'},
        {'text': 'Instructions', 'key': 'instructions'},
        {'text': 'View Scores', 'key': 'scores'},
        {'text': 'Settings', 'key': 'settings'}
    ]
    button_rects = []
    for i, btn in enumerate(buttons):
        rect = pygame.Rect(screen.get_width()//2 - 100, 220 + i*80, 200, 60)
        button_rects.append(rect)
    while True:
        theme = get_theme()
        BG_COLOR = theme['BG_COLOR']
        TITLE_COLOR = theme['TITLE_COLOR']
        BUTTON_COLOR = theme['BUTTON_COLOR']
        BUTTON_HOVER = theme['BUTTON_HOVER']
        TEXT_COLOR = theme['TEXT_COLOR']
        screen.fill(BG_COLOR)
        title = font.render('CyberSec Training Game', True, TITLE_COLOR)
        screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 100))
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        for i, rect in enumerate(button_rects):
            color = BUTTON_HOVER if rect.collidepoint(mouse_pos) else BUTTON_COLOR
            draw_button(screen, rect, buttons[i]['text'], button_font, color, TEXT_COLOR)
            if clicked and rect.collidepoint(mouse_pos):
                pygame.time.wait(150)
                return buttons[i]['key']
        pygame.display.flip()

def level_select_screen(screen, unlocked_levels):
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    TEXT_COLOR = theme['TEXT_COLOR']
    font = pygame.font.SysFont('arial', 36)
    button_font = pygame.font.SysFont('arial', 28)
    title = font.render('Select Level', True, TITLE_COLOR)
    width, height = screen.get_width(), screen.get_height()
    levels = [
        {'name': 'Level 1: Spot Phishing', 'key': 'level1'},
        {'name': 'Level 2: Secure Password', 'key': 'level2'},
        {'name': 'Level 3: Avoid Malware', 'key': 'level3'},
        {'name': 'Level 4: Match Threats', 'key': 'level4'},
        {'name': 'Final Boss: Virus Defense', 'key': 'level5'},
    ]
    button_rects = []
    for i, lvl in enumerate(levels):
        rect = pygame.Rect(width//2 - 200, 180 + i*90, 400, 60)
        button_rects.append(rect)
    back_rect = pygame.Rect(width//2 - 80, height - 90, 160, 50)
    running = True
    while running:
        theme = get_theme()
        BG_COLOR = theme['BG_COLOR']
        TITLE_COLOR = theme['TITLE_COLOR']
        BUTTON_COLOR = theme['BUTTON_COLOR']
        BUTTON_HOVER = theme['BUTTON_HOVER']
        TEXT_COLOR = theme['TEXT_COLOR']
        screen.fill(BG_COLOR)
        screen.blit(title, (width//2 - title.get_width()//2, 60))
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        for i, rect in enumerate(button_rects):
            lvl = levels[i]
            # Only unlock level1 by default, others only if in unlocked_levels
            if lvl['key'] == 'level1':
                unlocked = True
            elif lvl['key'] == 'level5':
                unlocked = 'level5' in unlocked_levels and 'level4' in unlocked_levels
            else:
                unlocked = lvl['key'] in unlocked_levels
            color = BUTTON_HOVER if rect.collidepoint(mouse_pos) and unlocked else BUTTON_COLOR
            # Draw button background
            pygame.draw.rect(screen, color, rect, border_radius=8)
            # Prepare level name and LOCKED label
            lock = None
            lock_width = 0
            if not unlocked:
                lock_font = pygame.font.SysFont('arial', 22, bold=True)
                lock = lock_font.render('LOCKED', True, (255,60,60))
                lock_width = lock.get_width() + 24
            # Shrink or truncate level name if needed
            max_text_width = rect.width - lock_width - 32
            level_name = lvl['name']
            text_font = button_font
            label = text_font.render(level_name, True, TEXT_COLOR)
            min_font_size = 16
            font_size = button_font.get_height()
            while label.get_width() > max_text_width and font_size > min_font_size:
                font_size -= 2
                text_font = pygame.font.SysFont('arial', font_size)
                label = text_font.render(level_name, True, TEXT_COLOR)
            if label.get_width() > max_text_width:
                # Truncate with ellipsis
                for cut in range(len(level_name), 0, -1):
                    truncated = level_name[:cut] + '...'
                    label = text_font.render(truncated, True, TEXT_COLOR)
                    if label.get_width() <= max_text_width:
                        level_name = truncated
                        break
            # Draw level name
            label_rect = label.get_rect()
            label_rect.centery = rect.centery
            label_rect.left = rect.left + 18
            screen.blit(label, label_rect)
            # Draw LOCKED label
            if lock:
                lock_rect = lock.get_rect()
                lock_rect.centery = rect.centery
                lock_rect.right = rect.right - 18
                screen.blit(lock, lock_rect)
            if clicked and rect.collidepoint(mouse_pos) and unlocked:
                return lvl['key']
        draw_button(screen, back_rect, 'Back', button_font, BUTTON_COLOR, TEXT_COLOR)
        if clicked and back_rect.collidepoint(mouse_pos):
            return 'back'
        pygame.display.flip()

THEMES = [
    {'name': 'Light', 'BG_COLOR': (240,240,240), 'TITLE_COLOR': (30,30,60), 'BUTTON_COLOR': (200,200,220), 'BUTTON_HOVER': (180,180,200), 'BUTTON_SAFE_HOVER': (120,255,120), 'TEXT_COLOR': (30,30,60), 'SLIDER_BG': (200,200,220), 'SLIDER_FG': (70,130,180)},
    {'name': 'Dark', 'BG_COLOR': (30,30,60), 'TITLE_COLOR': (255,255,255), 'BUTTON_COLOR': (70,130,180), 'BUTTON_HOVER': (100,180,220), 'BUTTON_SAFE_HOVER': (120,255,120), 'TEXT_COLOR': (255,255,255), 'SLIDER_BG': (60,60,100), 'SLIDER_FG': (57,255,20)},
    {'name': 'Hacker', 'BG_COLOR': (16,24,32), 'TITLE_COLOR': (57,255,20), 'BUTTON_COLOR': (60,220,180), 'BUTTON_HOVER': (120,255,220), 'BUTTON_SAFE_HOVER': (120,255,120), 'TEXT_COLOR': (57,255,20), 'SLIDER_BG': (30,40,60), 'SLIDER_FG': (57,255,20)}
]
current_theme_idx = 1  # Default to Dark

def get_theme():
    return THEMES[current_theme_idx]

def set_theme(idx):
    global current_theme_idx
    current_theme_idx = idx % len(THEMES)

sfx_volume = 1.0

def get_sfx_volume():
    global sfx_volume
    return sfx_volume

def set_sfx_volume(vol):
    global sfx_volume
    sfx_volume = max(0.0, min(1.0, vol))

def settings_screen(screen):
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    SLIDER_BG = theme['SLIDER_BG']
    SLIDER_FG = theme['SLIDER_FG']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    TEXT_COLOR = theme['TEXT_COLOR']
    font = pygame.font.SysFont('arial', 48)
    label_font = pygame.font.SysFont('arial', 32)
    button_font = pygame.font.SysFont('arial', 32)
    # Get current volumes
    current_volume = pygame.mixer.music.get_volume() if pygame.mixer.get_init() else 1.0
    sfx_vol = get_sfx_volume()
    # Layout positions
    width, height = screen.get_width(), screen.get_height()
    # Precompute rects
    title_y = 60
    music_label_y = title_y + 80
    music_slider_y = music_label_y + 50
    music_percent_y = music_slider_y + 40
    sfx_label_y = music_slider_y + 90
    sfx_slider_y = sfx_label_y + 70
    sfx_percent_y = sfx_slider_y + 40
    theme_btn_y = sfx_slider_y + 100
    back_btn_y = theme_btn_y + 100
    slider_rect = pygame.Rect(width//2 - 180, music_slider_y, 360, 20)
    sfx_slider_rect = pygame.Rect(width//2 - 180, sfx_slider_y, 360, 20)
    knob_radius = 22
    theme_btn_rect = pygame.Rect(width//2 - 140, theme_btn_y, 280, 60)
    back_rect = pygame.Rect(width//2 - 80, back_btn_y, 160, 50)
    dragging = False
    dragging_sfx = False
    while True:
        theme = get_theme()
        BG_COLOR = theme['BG_COLOR']
        TITLE_COLOR = theme['TITLE_COLOR']
        SLIDER_BG = theme['SLIDER_BG']
        SLIDER_FG = theme['SLIDER_FG']
        BUTTON_COLOR = theme['BUTTON_COLOR']
        BUTTON_HOVER = theme['BUTTON_HOVER']
        TEXT_COLOR = theme['TEXT_COLOR']
        screen.fill(BG_COLOR)
        # Title
        title_surf = font.render('Settings', True, TITLE_COLOR)
        screen.blit(title_surf, (width//2 - title_surf.get_width()//2, title_y))
        # Music Volume label
        music_label = label_font.render('Music Volume', True, TEXT_COLOR)
        screen.blit(music_label, (width//2 - music_label.get_width()//2, music_label_y))
        # Music slider
        pygame.draw.rect(screen, SLIDER_BG, slider_rect, border_radius=8)
        fill_width = int(slider_rect.width * current_volume)
        fill_rect = pygame.Rect(slider_rect.x, slider_rect.y, fill_width, slider_rect.height)
        pygame.draw.rect(screen, SLIDER_FG, fill_rect, border_radius=8)
        knob_x = slider_rect.x + fill_width
        knob_y = slider_rect.y + slider_rect.height//2
        pygame.draw.circle(screen, SLIDER_FG, (knob_x, knob_y), knob_radius)
        percent = int(current_volume * 100)
        percent_label = label_font.render(f'{percent}%', True, TEXT_COLOR)
        screen.blit(percent_label, (width//2 - percent_label.get_width()//2, music_percent_y))
        # SFX Volume label
        sfx_label = label_font.render('SFX Volume', True, TEXT_COLOR)
        screen.blit(sfx_label, (width//2 - sfx_label.get_width()//2, sfx_label_y))
        # SFX slider
        pygame.draw.rect(screen, SLIDER_BG, sfx_slider_rect, border_radius=8)
        sfx_fill_width = int(sfx_slider_rect.width * sfx_vol)
        sfx_fill_rect = pygame.Rect(sfx_slider_rect.x, sfx_slider_rect.y, sfx_fill_width, sfx_slider_rect.height)
        pygame.draw.rect(screen, SLIDER_FG, sfx_fill_rect, border_radius=8)
        sfx_knob_x = sfx_slider_rect.x + sfx_fill_width
        sfx_knob_y = sfx_slider_rect.y + sfx_slider_rect.height//2
        pygame.draw.circle(screen, SLIDER_FG, (sfx_knob_x, sfx_knob_y), knob_radius)
        sfx_percent = int(sfx_vol * 100)
        sfx_percent_label = label_font.render(f'{sfx_percent}%', True, TEXT_COLOR)
        screen.blit(sfx_percent_label, (width//2 - sfx_percent_label.get_width()//2, sfx_percent_y))
        # Theme button
        theme_name = get_theme()['name']
        draw_button(screen, theme_btn_rect, f"Theme: {theme_name}", button_font, BUTTON_COLOR, TEXT_COLOR)
        # Back button
        draw_button(screen, back_rect, 'Back', button_font, BUTTON_COLOR, TEXT_COLOR)
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_rect.collidepoint(mouse_pos):
                    pygame.time.wait(150)
                    return 'back'
                knob_rect = pygame.Rect(knob_x-knob_radius, knob_y-knob_radius, knob_radius*2, knob_radius*2)
                if knob_rect.collidepoint(mouse_pos):
                    dragging = True
                sfx_knob_rect = pygame.Rect(sfx_knob_x-knob_radius, sfx_knob_y-knob_radius, knob_radius*2, knob_radius*2)
                if sfx_knob_rect.collidepoint(mouse_pos):
                    dragging_sfx = True
                if theme_btn_rect.collidepoint(mouse_pos):
                    set_theme(current_theme_idx + 1)
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                dragging = False
                dragging_sfx = False
            if event.type == pygame.MOUSEMOTION:
                if dragging:
                    rel_x = min(max(mouse_pos[0], slider_rect.x), slider_rect.x + slider_rect.width)
                    current_volume = (rel_x - slider_rect.x) / slider_rect.width
                    if pygame.mixer.get_init():
                        pygame.mixer.music.set_volume(current_volume)
                if dragging_sfx:
                    rel_x = min(max(mouse_pos[0], sfx_slider_rect.x), sfx_slider_rect.x + sfx_slider_rect.width)
                    sfx_vol = (rel_x - sfx_slider_rect.x) / sfx_slider_rect.width
                    set_sfx_volume(sfx_vol)
        pygame.display.flip()

def instructions_screen(screen):
    import pygame
    from textwrap import wrap
    import time
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    TEXT_COLOR = theme['TEXT_COLOR']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    font = pygame.font.SysFont('arial', 44)
    text_font = pygame.font.SysFont('arial', 28)
    button_font = pygame.font.SysFont('arial', 32)
    width, height = screen.get_width(), screen.get_height()
    title = font.render('Instructions', True, TITLE_COLOR)
    instructions = (
        "Welcome to the CyberSec Training Game!\n\n"
        "How to Play:\n"
        "- Use your mouse to navigate menus, select answers and interact with the game.\n"
        "- The game starts with a cutscene introducing key cybersecurity concepts.\n"
        "- Complete levels in order to unlock the final boss.\n\n"
        "Level 1: Spot the Phishing Email\n"
        "  - Read the email and decide if it's phishing or legitimate.\n"
        "  - Get 5 correct in a row to pass.\n"
        "  - Tips and feedback are provided after each answer.\n\n"
        "Level 2: Create a Secure Password\n"
        "  - Pick the strongest password from the options.\n"
        "  - Then create your own strong password in the textbox.\n"
        "  - Real-time feedback helps you improve your password.\n\n"
        "Level 3: Avoid Malware\n"
        "  - Find and click the safe download button on fake webpages.\n"
        "  - The correct answer is randomised and only highlighted after selection.\n"
        "  - Avoid suspicious or misleading buttons.\n\n"
        "Level 4: Match Threats & Countermeasures\n"
        "  - Match each cyber threat to its correct defense.\n"
        "  - Click to select a threat, then its countermeasure.\n"
        "  - Complete all matches before time runs out.\n\n"
        "Final Boss: Cyber Invaders\n"
        "  - Use LEFT/RIGHT arrow keys to move your spaceship.\n"
        "  - Press SPACEBAR to shoot.\n"
        "  - Shoot the BAD terms (red) to earn points.\n"
        "  - Avoid shooting the GOOD terms (green) or you'll lose a life.\n"
        "  - Only one bullet can be on screen at a time.\n"
        "  - The game ends when all bad terms are destroyed or you lose all lives.\n\n"
        "Scoring:\n"
        "- Faster answers earn more points (max 100 per question).\n"
        "- Incorrect answers or missed threats deduct points.\n"
        "- Your score is shown at the top during each level.\n"
        "- View detailed scores and reset them from the Scores page.\n\n"
        "Settings:\n"
        "- Adjust music and sound effects volume with sliders.\n"
        "- Change the game theme (Light, Dark, Hacker).\n\n"
        "Navigation:\n"
        "- Use the 'Back', 'Main Menu', or 'Back to Level' buttons to return.\n"
        "- The cutscene can be skipped or revisited from the main menu.\n"
        "- Your progress and score are saved as you play.\n\n"
        "Tips:\n"
        "- Read all instructions and feedback carefully.\n"
        "- Try to get streaks for bonus progress.\n"
        "- Have fun and learn to stay safe online!"
    )
    lines = []
    for paragraph in instructions.split('\n'):
        lines.extend(wrap(paragraph, 60) if paragraph else [''])
    line_height = 34
    content_height = len(lines) * line_height
    scroll_offset = 0.0
    target_scroll = 0.0
    max_scroll = max(0, content_height - (height - 180))
    back_rect = pygame.Rect(width//2 - 80, height - 90, 160, 50)
    running = True
    clock = pygame.time.Clock()
    while running:
        theme = get_theme()
        BG_COLOR = theme['BG_COLOR']
        TITLE_COLOR = theme['TITLE_COLOR']
        TEXT_COLOR = theme['TEXT_COLOR']
        BUTTON_COLOR = theme['BUTTON_COLOR']
        BUTTON_HOVER = theme['BUTTON_HOVER']
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_rect.collidepoint(event.pos):
                    return 'back'
            if event.type == pygame.MOUSEWHEEL:
                target_scroll -= event.y * 20  # smaller step for smoothness
                target_scroll = max(0, min(target_scroll, max_scroll))
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    target_scroll = min(target_scroll + 20, max_scroll)
                elif event.key == pygame.K_UP:
                    target_scroll = max(target_scroll - 20, 0)
        # Smoothly animate scroll_offset toward target_scroll
        scroll_offset += (target_scroll - scroll_offset) * 0.25
        if abs(target_scroll - scroll_offset) < 1:
            scroll_offset = target_scroll
        screen.fill(BG_COLOR)
        screen.blit(title, (width//2 - title.get_width()//2, 40))
        y = 120 - int(scroll_offset)
        for line in lines:
            if 100 < y < height - 120:
                surf = text_font.render(line, True, TEXT_COLOR)
                screen.blit(surf, (80, y))
            y += line_height
        draw_button(screen, back_rect, 'Back', button_font, BUTTON_COLOR, TEXT_COLOR)
        pygame.display.flip()
        clock.tick(60)

def scores_screen(screen):
    import pygame
    from levels import get_level_scores, ScoreManager
    from textwrap import wrap
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    TEXT_COLOR = theme['TEXT_COLOR']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    font = pygame.font.SysFont('arial', 44)
    label_font = pygame.font.SysFont('arial', 30)
    button_font = pygame.font.SysFont('arial', 32)
    width, height = screen.get_width(), screen.get_height()
    title = font.render('Your Scores', True, TITLE_COLOR)
    level_scores = get_level_scores()
    import main
    score_manager = getattr(main, 'score_manager', None)
    level_names = [
        ('level1', 'Level 1: Spot Phishing'),
        ('level2', 'Level 2: Secure Password'),
        ('level3', 'Level 3: Avoid Malware'),
        ('level4', 'Level 4: Match Threats'),
        ('level5', 'Final Boss: Virus Defense'),
    ]
    back_rect = pygame.Rect(width//2 - 80, height - 90, 160, 50)
    reset_rect = pygame.Rect(width//2 - 120, height - 170, 240, 50)
    running = True
    show_confirm = False
    while running:
        theme = get_theme()
        BG_COLOR = theme['BG_COLOR']
        TITLE_COLOR = theme['TITLE_COLOR']
        TEXT_COLOR = theme['TEXT_COLOR']
        BUTTON_COLOR = theme['BUTTON_COLOR']
        BUTTON_HOVER = theme['BUTTON_HOVER']
        screen.fill(BG_COLOR)
        screen.blit(title, (width//2 - title.get_width()//2, 60))
        scores = level_scores.get_all()
        total = level_scores.get_total()
        y = 160
        for key, name in level_names:
            score = scores.get(key, 0)
            label = label_font.render(f'{name}:', True, TEXT_COLOR)
            value = label_font.render(f'{score}', True, (255,255,0))
            screen.blit(label, (width//2 - 220, y))
            screen.blit(value, (width//2 + 180, y))
            y += 54
        total_label = label_font.render('Total Points:', True, TITLE_COLOR)
        total_value = label_font.render(f'{total}', True, (60,255,120))
        screen.blit(total_label, (width//2 - 220, y+20))
        screen.blit(total_value, (width//2 + 180, y+20))
        draw_button(screen, back_rect, 'Back', button_font, BUTTON_COLOR, TEXT_COLOR)
        draw_button(screen, reset_rect, 'Reset Scores', button_font, (220,60,60), (255,255,255))
        if show_confirm:
            overlay = pygame.Surface((width, height), pygame.SRCALPHA)
            overlay.fill((0,0,0,180))
            screen.blit(overlay, (0,0))
            dialog_w, dialog_h = 540, 270
            dialog_rect = pygame.Rect(width//2 - dialog_w//2, height//2 - dialog_h//2, dialog_w, dialog_h)
            pygame.draw.rect(screen, (40,40,80), dialog_rect, border_radius=16)
            pygame.draw.rect(screen, (120,255,220), dialog_rect, 4, border_radius=16)
            msg_font = pygame.font.SysFont('arial', 28)
            # Word-wrap the message
            msg1_lines = wrap('Are you sure you want to reset all scores?', 28)
            msg2 = 'This cannot be undone.'
            y_msg = dialog_rect.y + 36
            for line in msg1_lines:
                surf = msg_font.render(line, True, (255,255,255))
                screen.blit(surf, (width//2 - surf.get_width()//2, y_msg))
                y_msg += surf.get_height() + 2
            surf2 = msg_font.render(msg2, True, (255,120,120))
            screen.blit(surf2, (width//2 - surf2.get_width()//2, y_msg + 8))
            # Yes/Cancel buttons
            button_width = 160
            button_height = 48
            button_gap = 24
            yes_rect = pygame.Rect(width//2 - button_width - button_gap//2, dialog_rect.y + dialog_h - 70, button_width, button_height)
            cancel_rect = pygame.Rect(width//2 + button_gap//2, dialog_rect.y + dialog_h - 70, button_width, button_height)
            draw_button(screen, yes_rect, 'Yes, Reset', button_font, (220,60,60), (255,255,255))
            draw_button(screen, cancel_rect, 'Cancel', button_font, BUTTON_COLOR, TEXT_COLOR)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if show_confirm:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if yes_rect.collidepoint(event.pos):
                        level_scores.reset_scores()
                        if score_manager:
                            score_manager.reset()
                        show_confirm = False
                        pygame.time.wait(200)
                    elif cancel_rect.collidepoint(event.pos):
                        show_confirm = False
                        pygame.time.wait(120)
            else:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if back_rect.collidepoint(event.pos):
                        return 'back'
                    if reset_rect.collidepoint(event.pos):
                        show_confirm = True 