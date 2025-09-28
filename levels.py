# levels.py
# This module contains all the level logic, scoring and utility functions for the CyberSec Training Game.
# Each level is implemented as a function that handles its own UI, logic and feedback.
# The file also includes score management, text wrapping and UI helpers.

import pygame
from ui import draw_button, get_theme, get_sfx_volume
import random
import time

class ScoreManager:
    """
    Manages the player's score for the current session.
    Provides methods to add, deduct, reset and retrieve the score.
    """
    def __init__(self):
        self._score = 0  # Initialise score to zero at the start of each session
    def add_points(self, points):
        """
        Add points to the current score.
        Args:
            points (int): Number of points to add.
        """
        self._score += points
        self._log_score_change(points)  # Log the change for debugging
    def deduct_points(self, points):
        """
        Deduct points from the current score, but never go below zero.
        Args:
            points (int): Number of points to deduct.
        """
        self._score = max(0, self._score - points)
        self._log_score_change(-points)
    def get_score(self):
        """
        Returns the current score.
        Returns:
            int: The player's current score.
        """
        return self._score
    def reset(self):
        """
        Resets the score to zero.
        """
        self._score = 0
    def _log_score_change(self, points):
        """
        Prints a log message whenever the score changes.
        Args:
            points (int): The amount the score changed by.
        """
        print(f"Score changed by {points}, new score: {self._score}")

class LevelScores:
    """
    Tracks per-level and total scores for the player.
    Used for displaying scores and resetting progress.
    """
    def __init__(self):
        # Dictionary to store scores for each level
        self.scores = {'level1': 0, 'level2': 0, 'level3': 0, 'level4': 0, 'level5': 0}
    def set_score(self, level, score):
        """
        Set the score for a specific level.
        Args:
            level (str): Level key (e.g., 'level1')
            score (int): Score to set
        """
        if level in self.scores:
            self.scores[level] = score
    def get_score(self, level):
        """
        Get the score for a specific level.
        Args:
            level (str): Level key
        Returns:
            int: Score for the level
        """
        return self.scores.get(level, 0)
    def get_total(self):
        """
        Get the total score across all levels.
        Returns:
            int: Total score
        """
        return sum(self.scores.values())
    def get_all(self):
        """
        Get a copy of all level scores.
        Returns:
            dict: Copy of scores dictionary
        """
        return self.scores.copy()
    def reset_scores(self):
        """
        Reset all level scores to zero.
        """
        for k in self.scores:
            self.scores[k] = 0

# Create a global instance for persistent score tracking
level_scores = LevelScores()

def get_level_scores():
    """
    Returns the global LevelScores instance.
    """
    return level_scores

def wrap_text(text, font, max_width):
    """
    Helper function to word-wrap text for rendering in a given width.
    Returns a list of lines that fit within max_width.
    Args:
        text (str): The text to wrap.
        font (pygame.font.Font): The font used for measuring text width.
        max_width (int): Maximum width in pixels for each line.
    Returns:
        list[str]: List of wrapped lines.
    """
    words = text.split(' ')
    lines = []
    current_line = ''
    for word in words:
        test_line = current_line + (' ' if current_line else '') + word
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    return lines

def level_template_screen(screen, level_num):
    """
    Template for a simple multiple-choice level.
    Used for prototyping or as a fallback.
    Args:
        screen (pygame.Surface): The game window surface.
        level_num (int): The level number to display.
    Returns:
        dict: {'selected': int, 'correct': bool}
    """
    BG_COLOR = (40, 40, 80)
    QUESTION_COLOR = (255, 255, 255)
    BUTTON_COLOR = (60, 160, 100)
    BUTTON_HOVER = (100, 220, 150)
    FEEDBACK_COLOR = (255, 255, 255)
    font = pygame.font.SysFont('arial', 30)
    button_font = pygame.font.SysFont('arial', 24)
    
    # Placeholder question/answers
    question = f'Level {level_num}: What is the correct answer?'
    answers = ['Option A', 'Option B', 'Option C', 'Option D']
    correct_index = 1
    button_rects = []
    for i, ans in enumerate(answers):
        rect = pygame.Rect(250, 200 + i*70, 300, 50)
        button_rects.append(rect)
    feedback = ''
    selected = None
    running = True
    while running:
        screen.fill(BG_COLOR)
        q_surface = font.render(question, True, QUESTION_COLOR)
        screen.blit(q_surface, (screen.get_width()//2 - q_surface.get_width()//2, 100))
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        for i, rect in enumerate(button_rects):
            color = BUTTON_HOVER if rect.collidepoint(mouse_pos) else BUTTON_COLOR
            draw_button(screen, rect, answers[i], button_font, color, (255,255,255))
            if clicked and rect.collidepoint(mouse_pos):
                selected = i
                if i == correct_index:
                    feedback = 'Correct!'
                else:
                    feedback = 'Incorrect.'
                running = False
        if feedback:
            fb_surface = font.render(feedback, True, FEEDBACK_COLOR)
            screen.blit(fb_surface, (screen.get_width()//2 - fb_surface.get_width()//2, 500))
        pygame.display.flip()
        if not running:
            pygame.time.wait(1000)
    return {'selected': selected, 'correct': selected == correct_index}

def typewriter_effect(screen, text, font, color, bg_color, duration=5.0):
    """
    Simulates a typewriter effect for text rendering.
    Args:
        screen (pygame.Surface): The game window surface.
        text (str): The text to type out.
        font (pygame.font.Font): The font to use for rendering.
        color (tuple): The color of the text.
        bg_color (tuple): The background color to fill the screen with.
        duration (float): The total duration in seconds for the effect.
    """
    import time
    screen.fill(bg_color)
    pygame.display.flip()
    max_width = screen.get_width() - 80
    lines = wrap_text(text, font, max_width)
    total_chars = sum(len(line) for line in lines)
    delay = duration / max(total_chars, 1)  # Calculate delay per character
    y_start = screen.get_height()//2 - (len(lines)*font.get_height())//2
    for line_num, line in enumerate(lines):
        displayed = ''
        for i in range(len(line)):
            displayed = line[:i+1]
            screen.fill(bg_color)
            # Draw previous lines fully
            for prev in range(line_num):
                prev_surf = font.render(lines[prev], True, color)
                screen.blit(prev_surf, (screen.get_width()//2 - prev_surf.get_width()//2, y_start + prev*font.get_height()))
            # Draw current line as typewriter
            surf = font.render(displayed, True, color)
            screen.blit(surf, (screen.get_width()//2 - surf.get_width()//2, y_start + line_num*font.get_height()))
            pygame.display.flip()
            pygame.time.wait(int(delay * 1000))  # Wait for the next character
    pygame.time.wait(700)  # Pause at the end for dramatic effect


def level1_spot_phishing_email(screen, score_manager):
    """
    Handles the phishing email detection level.
    Presents a series of emails and asks the player to identify phishing attempts.
    Tracks streaks, provides feedback and awards points for correct answers.
    Args:
        screen (pygame.Surface): The game window surface.
        score_manager (ScoreManager): Manages the player's score.
    Returns:
        dict: {'passed': bool, 'correct': int}
    """
    try:
        # Play background music for the level
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Level.mp3')
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f'Audio error: {e}')
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    QUESTION_COLOR = theme['TITLE_COLOR']
    EMAIL_BG = theme['SLIDER_BG']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    FEEDBACK_COLOR = theme['TITLE_COLOR']
    font = pygame.font.SysFont('arial', 26)
    email_font = pygame.font.SysFont('arial', 20)
    button_font = pygame.font.SysFont('arial', 22)
    scenario_font = pygame.font.SysFont('arial', 26, bold=True)
    scenario_text = 'You’re checking your email before school which one is phishing?'
    cyber_font = pygame.font.SysFont('consolas', 38, bold=True)
    # Play scenario text sound effect before typewriter intro
    try:
        sound = pygame.mixer.Sound('Text SOUND EFFECT.mp3')
        sound.play()
    except Exception as e:
        print(f'Sound effect error: {e}')
    typewriter_effect(screen, scenario_text, cyber_font, (57,255,20), (0,0,0), duration=5.0)
    pygame.time.wait(1500)

    # List of example phishing and legitimate emails for the questions
    questions = [
        {
            'email': 'Subject: Urgent! Your account has been compromised.\n\nDear user,\n\nWe noticed suspicious activity. Please click the link below to reset your password immediately.\n\n[Reset Password]\n\nThank you,\nSecurity Team',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Phishing emails often create urgency and ask you to click suspicious links.'
        },
        {
            'email': 'Subject: Your Amazon order has shipped!\n\nHi,\n\nYour order #12345 has shipped. Track your package here.\n\nThank you for shopping with us!',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate emails usually reference real orders and don’t ask for sensitive info.'
        },
        {
            'email': 'Subject: Update your payment information\n\nDear customer,\n\nYour payment could not be processed. Please update your info at the link below.\n\n[Update Info]\n\nBest,\nBank Support',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Banks rarely ask you to update info via email links.'
        },
        {
            'email': 'Subject: School Newsletter\n\nHello students,\n\nHere is the monthly newsletter. No action needed.\n\nBest,\nPrincipal',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate school emails don’t ask for personal info or urgent action.'
        },
        {
            'email': 'Subject: Win a free iPhone!\n\nCongratulations! You have been selected. Click here to claim your prize.',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Phishing emails often promise prizes to trick you.'
        },
        {
            'email': 'Subject: Action Required: Confirm your email address\n\nDear user,\n\nPlease confirm your email address by clicking the link below.\n\n[Confirm Email]\n\nIf you did not request this, ignore this message.',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Unsolicited requests to confirm your email can be phishing.'
        },
        {
            'email': 'Subject: Reminder: Parent-Teacher Conference\n\nDear Parent,\n\nThis is a reminder for your upcoming parent-teacher conference on Friday at 3pm.\n\nBest regards,\nSchool Office',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate school reminders do not ask for sensitive information.'
        },
        {
            'email': 'Subject: Your package is waiting!\n\nWe couldn’t deliver your package. Please pay a small fee to reschedule delivery.\n\n[Pay Now]',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Phishing emails often ask for payment to release a package.'
        },
        {
            'email': 'Subject: Library Book Due Notice\n\nHello,\n\nThis is a reminder that your library book is due next week. Please return or renew it to avoid late fees.\n\nThank you,\nLocal Library',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate reminders from libraries do not ask for personal or payment info.'
        },
        {
            'email': 'Subject: Security Alert: Unusual sign-in attempt\n\nWe detected an unusual sign-in attempt. If this was not you, please secure your account.\n\n[Secure Account]',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Security alerts with links can be phishing. Always check the sender.'
        },
        {
            'email': 'Subject: Field Trip Permission Slip\n\nDear Parent,\n\nPlease sign and return the attached permission slip for the upcoming field trip.\n\nThank you,\nTeacher',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate school emails may ask for forms, but not for login or payment.'
        },
        {
            'email': 'Subject: You have a voicemail\n\nClick here to listen to your new voicemail message.',
            'options': ['Phishing', 'Legitimate'],
            'correct': 0,
            'tip': 'Unexpected emails with links to listen to voicemails are often phishing.'
        },
        {
            'email': 'Subject: Summer Camp Registration\n\nHello,\n\nRegistration for summer camp is now open. Visit our website to sign up.\n\nBest,\nCamp Coordinator',
            'options': ['Phishing', 'Legitimate'],
            'correct': 1,
            'tip': 'Legitimate event emails direct you to official websites, not suspicious links.'
        },
    ]

    streak = 0  # Number of correct answers in a row
    total_correct = 0  # Total number of correct answers
    question_indices = list(range(len(questions)))
    random.shuffle(question_indices)  # Shuffle questions for variety
    q_ptr = 0  # Pointer to current question
    running = True
    feedback = ''
    tip = ''
    selected = None
    while running:
        # Check for win/loss conditions
        if streak >= 5:
            # Player passed the level after 5 correct answers in a row
            return {'passed': True, 'correct': total_correct}
        if q_ptr >= len(question_indices):
            # Ran out of questions before passing
            return {'passed': False, 'correct': total_correct}
        q = questions[question_indices[q_ptr]]
        q_ptr += 1
        answered = False
        feedback = ''
        tip = ''
        selected = None
        # Button setup for answer options
        button_rects = []
        for i, ans in enumerate(q['options']):
            rect = pygame.Rect(screen.get_width()//2 - 200, 480 + i*100, 400, 45)  # Moved further down and more spacing
            button_rects.append(rect)
        # Navigation buttons
        menu_rect = pygame.Rect(30, 40, 160, 50)
        select_rect = pygame.Rect(210, 40, 220, 50)
        # Email display box
        email_box_rect = pygame.Rect(screen.get_width()//2 - 400, 170, 800, 220)
        start_time = time.time()  # Start timer for speed-based scoring
        # Main question loop
        while not answered:
            screen.fill(BG_COLOR)
            # Draw level title
            title = font.render('Level 1: Spot the Phishing Email', True, QUESTION_COLOR)
            screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 120))
            # Draw email box with glow effect
            draw_glow_rect(screen, email_box_rect, EMAIL_BG, (57,255,20,80), border_radius=10, glow_size=12)
            email_lines = q['email'].split('\n')
            y_offset = 190
            for line in email_lines:
                wrapped = wrap_text(line, email_font, 760)
                for wline in wrapped:
                    line_surf = email_font.render(wline, True, (230,230,230))
                    screen.blit(line_surf, (screen.get_width()//2 - line_surf.get_width()//2, y_offset))
                    y_offset += 28
            # Draw answer buttons
            mouse_pos = pygame.mouse.get_pos()
            clicked = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    clicked = True
            # Draw main menu button
            draw_button(screen, menu_rect, 'Main Menu', font, (70, 130, 180), (255,255,255))
            draw_button(screen, select_rect, 'Back to Level', font, (100, 180, 220), (255,255,255))
            if clicked and menu_rect.collidepoint(mouse_pos):
                return 'menu'
            if clicked and select_rect.collidepoint(mouse_pos):
                return 'level_select'
            for i, rect in enumerate(button_rects):
                color = BUTTON_HOVER if rect.collidepoint(mouse_pos) else BUTTON_COLOR
                draw_glow_rect(screen, rect, color, (120,255,220,80), border_radius=10, glow_size=12)
                draw_button(screen, rect, q['options'][i], button_font, color, (255,255,255))
                if clicked and rect.collidepoint(mouse_pos):
                    selected = i
                    if i == q['correct']:
                        feedback = 'Correct!'
                        streak += 1
                        total_correct += 1
                        elapsed = time.time() - start_time
                        # Speed-based scoring: faster answers earn more points
                        if elapsed < 1:
                            points = 100
                        elif elapsed < 2:
                            points = 80
                        elif elapsed < 3:
                            points = 60
                        elif elapsed < 4:
                            points = 40
                        else:
                            points = 20
                        score_manager.add_points(points)
                        try:
                            sound = pygame.mixer.Sound('correct.mp3')
                            sound.set_volume(get_sfx_volume())
                            sound.play()
                        except Exception as e:
                            print(f'Sound error: {e}')
                    else:
                        feedback = 'Incorrect.'
                        streak = 0  # Reset streak on wrong answer
                        score_manager.deduct_points(25)
                        try:
                            sound = pygame.mixer.Sound('answer-wrong.mp3')
                            sound.set_volume(get_sfx_volume())
                            sound.play()
                        except Exception as e:
                            print(f'Sound error: {e}')
                    tip = q['tip']  # Show tip for the selected answer
                    answered = True
            # Show streak counter
            streak_surf = email_font.render(f'Streak: {streak}/5', True, (200,255,200))
            screen.blit(streak_surf, (screen.get_width() - streak_surf.get_width() - 40, 60))
            # Draw current score
            score_surf = email_font.render(f'Score: {score_manager.get_score()}', True, (255,255,0))
            screen.blit(score_surf, (40, 100))
            pygame.display.flip()
        # Show feedback and tip below the last button
        last_button_rect = button_rects[-1]
        fb_surface = font.render(feedback, True, FEEDBACK_COLOR)
        tip_surface = email_font.render(tip, True, (255, 220, 180))
        fb_y = last_button_rect.bottom + 30
        tip_y = fb_y + fb_surface.get_height() + 10
        screen.blit(fb_surface, (screen.get_width()//2 - fb_surface.get_width()//2, fb_y))
        screen.blit(tip_surface, (screen.get_width()//2 - tip_surface.get_width()//2, tip_y))
        pygame.display.flip()
        pygame.time.wait(2200)  # Pause to let player read feedback
    return {'passed': False, 'correct': total_correct}


def analyze_password_strength(pw):
    """
    Analyses the strength of a password and provides tips.
    Args:
        pw (str): The password to analyse.
    Returns:
        list[str]: A list of tips for improving the password.
    """
    tips = []
    if len(pw) < 8:
        tips.append('Make it at least 8 characters.')
    if pw.lower() == pw or pw.upper() == pw:
        tips.append('Use both UPPER and lower case letters.')
    if not any(c.isdigit() for c in pw):
        tips.append('Add numbers.')
    if not any(c in '!@#$%^&*()-_=+[]{};:,.<>?/|\\' for c in pw):
        tips.append('Add special symbols (!@#$ etc).')
    if pw in ['password', '123456', 'letmein', 'qwerty', 'admin']:
        tips.append('Avoid common passwords.')
    if len(tips) == 0:
        tips.append('Great! Your password is strong.')
    return tips


def level2_create_secure_password(screen, score_manager):
    """
    Handles the password creation level.
    Presents password selection questions and then lets the player create their own password.
    Provides real-time feedback and awards points for strong passwords.
    Args:
        screen (pygame.Surface): The game window surface.
        score_manager (ScoreManager): Manages the player's score.
    Returns:
        dict: {'passed': bool, 'correct': int}
    """
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Level.mp3')
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f'Audio error: {e}')
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    QUESTION_COLOR = theme['TITLE_COLOR']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    FEEDBACK_COLOR = theme['TITLE_COLOR']
    font = pygame.font.SysFont('arial', 26)
    pw_font = pygame.font.SysFont('consolas', 22)
    button_font = pygame.font.SysFont('arial', 22)
    scenario_font = pygame.font.SysFont('arial', 26, bold=True)
    scenario_text = 'You’re signing up for a game pick a strong password'
    cyber_font = pygame.font.SysFont('consolas', 38, bold=True)
    # Play scenario text sound effect before typewriter intro
    try:
        sound = pygame.mixer.Sound('Text SOUND EFFECT.mp3')
        sound.play()
    except Exception as e:
        print(f'Sound effect error: {e}')
    typewriter_effect(screen, scenario_text, cyber_font, (57,255,20), (0,0,0), duration=5.0)
    pygame.time.wait(1500)

    # List of password selection questions
    questions = [
        {
            'prompt': 'Which password is the most secure?',
            'options': [
                'password123',
                'QwErTy2024',
                'letmein!',
                'T!g3r$7pL@n3t#'
            ],
            'correct': 3,
            'tips': [
                'Avoid common words and numbers like "password123".',
                'Mixing upper/lowercase is good, but add symbols and length.',
                'Simple phrases or words are easy to guess.',
                'Great! Use a mix of letters, numbers and symbols.'
            ]
        },
        {
            'prompt': 'Pick the strongest password:',
            'options': [
                'ilovecats',
                'C@t$2023!',
                '12345678',
                'catcatcat'
            ],
            'correct': 1,
            'tips': [
                'Avoid using dictionary words or phrases.',
                'Good! Use symbols, numbers and upper/lowercase.',
                'Never use simple number sequences.',
                'Repeating words is not secure.'
            ]
        },
        {
            'prompt': 'Which is the best password for your school account?',
            'options': [
                'School2024',
                'SchooL!2024$',
                'school',
                '2024school'
            ],
            'correct': 1,
            'tips': [
                'Add symbols and mix cases for more security.',
                'Excellent! Symbols and mixed case make it strong.',
                'Single words are easy to guess.',
                'Add more complexity with symbols and case.'
            ]
        },
        {
            'prompt': 'Choose the most secure password:',
            'options': [
                'abcdefg',
                'Abcdefg1',
                'A!b2C#d3',
                'password'
            ],
            'correct': 2,
            'tips': [
                'Short, simple passwords are weak.',
                'Add symbols for more strength.',
                'Great! Use symbols, numbers and mixed case.',
                'Never use common passwords.'
            ]
        },
        {
            'prompt': 'Which password would be hardest to crack?',
            'options': [
                'letmein',
                'LetmeIn!',
                'letmeinletmein',
                'L3tM31n!2024'
            ],
            'correct': 3,
            'tips': [
                'Avoid common phrases.',
                'Add more length and variety.',
                'Repeating words is not enough.',
                'Excellent! Long, complex and varied.'
            ]
        },
    ]

    streak = 0
    total_correct = 0
    import random
    question_indices = list(range(len(questions)))
    random.shuffle(question_indices)
    q_ptr = 0
    running = True
    feedback = ''
    tip = ''
    selected = None
    while running:
        if streak >= 3:
            # Password creation textbox after passing
            input_active = True
            user_pw = ''
            feedback_tips = []
            font_big = pygame.font.SysFont('arial', 28)
            input_rect = pygame.Rect(screen.get_width()//2 - 250, 370, 500, 50)
            # For all levels, set:
            menu_rect = pygame.Rect(30, 40, 160, 50)
            select_rect = pygame.Rect(210, 40, 220, 50)
            submit_msg = ''
            while input_active:
                screen.fill(BG_COLOR)
                title = font_big.render('Try making your own secure password!', True, (255,255,255))
                screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 250))
                draw_glow_rect(screen, input_rect, (16,24,32), (120,60,220,80), border_radius=10, glow_size=12)
                pw_display = user_pw  # Show actual password
                pw_surf = font_big.render(pw_display, True, (255,255,255))
                screen.blit(pw_surf, (input_rect.x+10, input_rect.y+8))
                feedback_tips = analyze_password_strength(user_pw)
                for i, tip in enumerate(feedback_tips):
                    tip_surf = pw_font.render(tip, True, (255, 220, 180))
                    screen.blit(tip_surf, (screen.get_width()//2 - tip_surf.get_width()//2, input_rect.y + 60 + i*30))
                from ui import draw_button
                draw_button(screen, menu_rect, 'Main Menu', font_big, (70, 130, 180), (255,255,255))
                draw_button(screen, select_rect, 'Back to Level', font_big, (100, 180, 220), (255,255,255))
                if submit_msg:
                    msg_surf = pw_font.render(submit_msg, True, (255,60,60))
                    screen.blit(msg_surf, (screen.get_width()//2 - msg_surf.get_width()//2, input_rect.y + 180))
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return 'quit'  # Allow quitting
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            # Only allow if password is strong
                            if len(feedback_tips) == 1 and feedback_tips[0].startswith('Great!'):
                                input_active = False
                                submit_msg = ''
                            else:
                                submit_msg = 'Password must meet all criteria!'
                        elif event.key == pygame.K_BACKSPACE:
                            user_pw = user_pw[:-1]
                        elif len(user_pw) < 32 and event.unicode.isprintable():
                            user_pw += event.unicode
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if menu_rect.collidepoint(pygame.mouse.get_pos()):
                            return 'menu'
                        if select_rect.collidepoint(pygame.mouse.get_pos()):
                            return 'level_select'
                pygame.display.flip()
            pygame.time.wait(1200)
            return {'passed': True, 'correct': total_correct}
        if q_ptr >= len(question_indices):
            return {'passed': False, 'correct': total_correct}
        q = questions[question_indices[q_ptr]]
        q_ptr += 1
        answered = False
        feedback = ''
        tip = ''
        selected = None
        button_rects = []
        for i, ans in enumerate(q['options']):
            rect = pygame.Rect(screen.get_width()//2 - 300, 320 + i*60, 600, 45)
            button_rects.append(rect)
        menu_rect = pygame.Rect(30, 40, 160, 50)
        select_rect = pygame.Rect(210, 40, 220, 50)
        start_time = time.time() 
        while not answered:
            screen.fill(BG_COLOR)
            # scenario_surf = scenario_font.render(scenario_text, True, (57,255,20))
            # screen.blit(scenario_surf, (screen.get_width()//2 - scenario_surf.get_width()//2, 100))
            title = font.render('Level 2: Create a Secure Password', True, QUESTION_COLOR)
            screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 140))
            scenario_surf = scenario_font.render(scenario_text, True, (57,255,20))
            screen.blit(scenario_surf, (screen.get_width()//2 - scenario_surf.get_width()//2, 100))
            prompt_lines = wrap_text(q['prompt'], font, 900)
            y_offset = 180
            for line in prompt_lines:
                line_surf = font.render(line, True, QUESTION_COLOR)
                screen.blit(line_surf, (screen.get_width()//2 - line_surf.get_width()//2, y_offset))
                y_offset += 32
            mouse_pos = pygame.mouse.get_pos()
            clicked = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    clicked = True
            from ui import draw_button
            draw_button(screen, menu_rect, 'Main Menu', font, (70, 130, 180), (255,255,255))
            draw_button(screen, select_rect, 'Back to Level', font, (100, 180, 220), (255,255,255))
            if clicked and menu_rect.collidepoint(mouse_pos):
                return 'menu'
            if clicked and select_rect.collidepoint(mouse_pos):
                return 'level_select'
            for i, rect in enumerate(button_rects):
                color = BUTTON_HOVER if rect.collidepoint(mouse_pos) else BUTTON_COLOR
                draw_glow_rect(screen, rect, color, (180,120,255,80), border_radius=10, glow_size=12)
                draw_button(screen, rect, q['options'][i], pw_font, color, (255,255,255))
                if clicked and rect.collidepoint(mouse_pos):
                    selected = i
                    if i == q['correct']:
                        feedback = 'Correct!'
                        streak += 1
                        total_correct += 1
                        elapsed = time.time() - start_time
                        # Speed-based scoring: faster answers earn more points
                        if elapsed < 1:
                            points = 100
                        elif elapsed < 2:
                            points = 80
                        elif elapsed < 3:
                            points = 60
                        elif elapsed < 4:
                            points = 40
                        else:
                            points = 20
                        score_manager.add_points(points)
                        try:
                            sound = pygame.mixer.Sound('correct.mp3')
                            sound.set_volume(get_sfx_volume())
                            sound.play()
                        except Exception as e:
                            print(f'Sound error: {e}')
                    else:
                        feedback = 'Incorrect.'
                        streak = 0  # Reset streak on wrong answer
                        score_manager.deduct_points(25)
                        try:
                            sound = pygame.mixer.Sound('answer-wrong.mp3')
                            sound.set_volume(get_sfx_volume())
                            sound.play()
                        except Exception as e:
                            print(f'Sound error: {e}')
                    tip = q['tips'][i]
                    answered = True
            streak_surf = pw_font.render(f'Streak: {streak}/3', True, (200,255,200))
            screen.blit(streak_surf, (screen.get_width() - streak_surf.get_width() - 40, 60))
            # Draw current score
            score_surf = pw_font.render(f'Score: {score_manager.get_score()}', True, (255,255,0))
            screen.blit(score_surf, (40, 100))
            pygame.display.flip()
        fb_surface = font.render(feedback, True, FEEDBACK_COLOR)
        tip_surface = pw_font.render(tip, True, (255, 220, 180))
        screen.blit(fb_surface, (screen.get_width()//2 - fb_surface.get_width()//2, 570))
        screen.blit(tip_surface, (screen.get_width()//2 - tip_surface.get_width()//2, 610))
        pygame.display.flip()
        pygame.time.wait(2200)  # Pause to let player read feedback
    return {'passed': False, 'correct': total_correct}

def level3_avoid_malware(screen, score_manager):
    """
    Handles the malware avoidance simulation level.
    Args:
        screen (pygame.Surface): The game window surface.
        score_manager (ScoreManager): Manages the player's score.
    Returns:
        dict: {'passed': bool}
    """
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Level.mp3')
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f'Audio error: {e}')
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    PAGE_BG = theme['SLIDER_BG']
    BUTTON_COLOR = theme['BUTTON_COLOR']
    BUTTON_HOVER = theme['BUTTON_HOVER']
    BUTTON_SAFE = theme['TITLE_COLOR']
    BUTTON_SAFE_HOVER = theme['BUTTON_SAFE_HOVER']
    TEXT_COLOR = theme['TITLE_COLOR']
    font = pygame.font.SysFont('arial', 28)
    button_font = pygame.font.SysFont('arial', 24)
    title_font = pygame.font.SysFont('arial', 36, bold=True)
    scenario_font = pygame.font.SysFont('arial', 26, bold=True)
    scenario_text = 'You clicked a sketchy link now avoid malware'
    cyber_font = pygame.font.SysFont('consolas', 38, bold=True)
    # Play scenario text sound effect before typewriter intro
    try:
        sound = pygame.mixer.Sound('Text SOUND EFFECT.mp3')
        sound.play()
    except Exception as e:
        print(f'Sound effect error: {e}')
    typewriter_effect(screen, scenario_text, cyber_font, (57,255,20), (0,0,0), duration=5.0)
    pygame.time.wait(1500)

    # Simulations: each is a dict with header, buttons and correct index
    simulations = [
        {
            'header': 'SuperFast Downloads',
            'buttons': [
                {'text': 'FREE DOWNLOAD', 'malware': True, 'rect': pygame.Rect(180, 320, 220, 60)},
                {'text': 'Speed Booster', 'malware': True, 'rect': pygame.Rect(420, 250, 200, 50)},
                {'text': 'Start Scan Now', 'malware': True, 'rect': pygame.Rect(650, 340, 220, 60)},
                {'text': 'Official Download', 'malware': False, 'rect': pygame.Rect(400, 420, 260, 70)},
                {'text': 'Remove Ads', 'malware': True, 'rect': pygame.Rect(220, 420, 160, 50)},
                {'text': 'Get Premium', 'malware': True, 'rect': pygame.Rect(700, 250, 180, 50)},
            ]
        },
        {
            'header': 'MediaPlayer Pro',
            'buttons': [
                {'text': 'Download Now', 'malware': True, 'rect': pygame.Rect(180, 320, 220, 60)},
                {'text': 'Install Toolbar', 'malware': True, 'rect': pygame.Rect(420, 250, 200, 50)},
                {'text': 'Official Player Download', 'malware': False, 'rect': pygame.Rect(400, 420, 260, 70)},
                {'text': 'Unlock HD', 'malware': True, 'rect': pygame.Rect(650, 340, 220, 60)},
                {'text': 'Remove Popups', 'malware': True, 'rect': pygame.Rect(220, 420, 160, 50)},
                {'text': 'Speed Up PC', 'malware': True, 'rect': pygame.Rect(700, 250, 180, 50)},
            ]
        },
        {
            'header': 'PC Cleaner Ultimate',
            'buttons': [
                {'text': 'Start Cleaning', 'malware': True, 'rect': pygame.Rect(180, 320, 220, 60)},
                {'text': 'Official Cleaner Download', 'malware': False, 'rect': pygame.Rect(400, 420, 260, 70)},
                {'text': 'Remove Viruses', 'malware': True, 'rect': pygame.Rect(420, 250, 200, 50)},
                {'text': 'Boost RAM', 'malware': True, 'rect': pygame.Rect(650, 340, 220, 60)},
                {'text': 'Get Premium', 'malware': True, 'rect': pygame.Rect(700, 250, 180, 50)},
            ]
        },
        {
            'header': 'GameZone Installer',
            'buttons': [
                {'text': 'Official Game Download', 'malware': False, 'rect': pygame.Rect(400, 420, 260, 70)},
                {'text': 'Unlock All Levels', 'malware': True, 'rect': pygame.Rect(180, 320, 220, 60)},
                {'text': 'Get Free Coins', 'malware': True, 'rect': pygame.Rect(420, 250, 200, 50)},
                {'text': 'Remove Ads', 'malware': True, 'rect': pygame.Rect(650, 340, 220, 60)},
                {'text': 'Speed Up Game', 'malware': True, 'rect': pygame.Rect(700, 250, 180, 50)},
            ]
        },
        {
            'header': 'PDF Converter Pro',
            'buttons': [
                {'text': 'Download PDF Converter', 'malware': True, 'rect': pygame.Rect(180, 320, 220, 60)},
                {'text': 'Official PDF Tool', 'malware': False, 'rect': pygame.Rect(400, 420, 260, 70)},
                {'text': 'Unlock All Features', 'malware': True, 'rect': pygame.Rect(650, 340, 220, 60)},
                {'text': 'Remove Watermark', 'malware': True, 'rect': pygame.Rect(220, 420, 160, 50)},
                {'text': 'Speed Up Conversion', 'malware': True, 'rect': pygame.Rect(700, 250, 180, 50)},
                {'text': 'FREE PDF to Word', 'malware': True, 'rect': pygame.Rect(420, 250, 200, 50)},
            ]
        },
    ]
    question = 'Which button is safe to click?'
    streak = 0
    required_streak = 3
    while True:
        sim = random.choice(simulations)  # Randomly select a simulation scenario
        buttons = sim['buttons'][:]
        random.shuffle(buttons)
        # --- Dynamically center and space buttons so they always fit ---
        # Split buttons into two rows (ceil division)
        import math
        n = len(buttons)
        n_row1 = (n + 1) // 2
        n_row2 = n - n_row1
        screen_width = screen.get_width()
        btn_width = 260
        btn_height = 60
        v_spacing = 60
        y_start = 320
        # Row 1
        if n_row1 > 0:
            total_width1 = n_row1 * btn_width + (n_row1 - 1) * 40
            x_start1 = (screen_width - total_width1) // 2
            for i in range(n_row1):
                buttons[i]['rect'].topleft = (x_start1 + i * (btn_width + 40), y_start)
        # Row 2
        if n_row2 > 0:
            total_width2 = n_row2 * btn_width + (n_row2 - 1) * 40
            x_start2 = (screen_width - total_width2) // 2
            for i in range(n_row2):
                buttons[n_row1 + i]['rect'].topleft = (x_start2 + i * (btn_width + 40), y_start + btn_height + v_spacing)
        lives = 2  # Player starts with 2 lives per simulation
        feedback = ''
        feedback_color = (255, 255, 255)
        running = True
        correct_clicked = False
        selected_btn = None  # Track which button was selected
        def play_sound(name):
            pass  # Placeholder for sound effects
        start_time = time.time()  # Start timer for speed-based scoring
        while running:
            menu_rect = pygame.Rect(30, 40, 160, 50)
            select_rect = pygame.Rect(210, 40, 220, 50)
            screen.fill(BG_COLOR)
            from ui import draw_button
            draw_button(screen, menu_rect, 'Main Menu', font, (70, 130, 180), (255,255,255))
            draw_button(screen, select_rect, 'Back to Level', font, (100, 180, 220), (255,255,255))
            # --- Remove blue border background rectangle ---
            header_font = pygame.font.SysFont('arial', 48, bold=True)
            header = header_font.render(sim['header'], True, (255, 255, 255))
            shadow = header_font.render(sim['header'], True, (40, 40, 80))
            shadow_offset = 3
            screen.blit(shadow, (screen.get_width()//2 - header.get_width()//2 + shadow_offset, 140 + shadow_offset))
            screen.blit(header, (screen.get_width()//2 - header.get_width()//2, 140))
            q_font = pygame.font.SysFont('arial', 32, bold=True)
            q_surface = q_font.render(question, True, (230, 230, 255))
            screen.blit(q_surface, (screen.get_width()//2 - q_surface.get_width()//2, 200))
            mouse_pos = pygame.mouse.get_pos()
            clicked = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'  # Allow quitting
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    clicked = True
            if clicked and menu_rect.collidepoint(mouse_pos):
                return 'menu'  # Return to main menu
            if clicked and select_rect.collidepoint(mouse_pos):
                return 'level_select'  # Return to level select
            # --- Draw all buttons for the simulation ---
            for btn in buttons:
                is_hover = btn['rect'].collidepoint(mouse_pos)
                base_color = (44, 62, 80)  # High-contrast dark blue
                hover_color = (52, 152, 219)  # Bright blue for hover
                correct_color = (39, 174, 96)  # Green for correct
                wrong_color = (192, 57, 43)   # Red for wrong
                text_color = (255,255,255)    # White text for contrast
                color = base_color
                if selected_btn is not None:
                    if btn is selected_btn:
                        color = correct_color if not btn['malware'] else wrong_color
                    elif not btn['malware'] and selected_btn['malware']:
                        color = correct_color
                elif is_hover:
                    color = hover_color
                draw_glow_rect(screen, btn['rect'], color, (120,255,120,80), border_radius=10, glow_size=12)
                min_font_size = 16
                font_size = max(button_font.get_height(), 24)
                text_font = pygame.font.SysFont('arial', font_size, bold=True)
                max_text_width = btn['rect'].width - 20
                label = text_font.render(btn['text'], True, text_color)
                while label.get_width() > max_text_width and font_size > min_font_size:
                    font_size -= 2
                    text_font = pygame.font.SysFont('arial', font_size, bold=True)
                    label = text_font.render(btn['text'], True, text_color)
                button_text = btn['text']
                if label.get_width() > max_text_width:
                    for cut in range(len(button_text), 0, -1):
                        truncated = button_text[:cut] + '...'
                        label = text_font.render(truncated, True, text_color)
                        if label.get_width() <= max_text_width:
                            button_text = truncated
                            break
                label_rect = label.get_rect(center=btn['rect'].center)
                screen.blit(label, label_rect)
                if clicked and is_hover and selected_btn is None:
                    selected_btn = btn
                    if btn['malware']:
                        feedback = 'Oops! That was malware!'
                        feedback_color = wrong_color
                        lives -= 1
                        score_manager.deduct_points(25)
                        play_sound('buzzer')
                    else:
                        feedback = 'Correct! This is the safe download.'
                        feedback_color = correct_color
                        play_sound('ding')
                        correct_clicked = True
                        elapsed = time.time() - start_time
                        if elapsed < 1:
                            points = 100
                        elif elapsed < 2:
                            points = 80
                        elif elapsed < 3:
                            points = 60
                        elif elapsed < 4:
                            points = 40
                        else:
                            points = 20
                        score_manager.add_points(points)
                        try:
                            sound = pygame.mixer.Sound('correct.mp3')
                            sound.set_volume(get_sfx_volume())
                            sound.play()
                        except Exception as e:
                            print(f'Sound error: {e}')
            lives_surf = font.render(f'Lives: {lives}', True, (220, 40, 40))
            screen.blit(lives_surf, (screen.get_width() - lives_surf.get_width() - 40, 120))
            streak_surf = font.render(f'Streak: {streak}/{required_streak}', True, (60, 120, 60))
            screen.blit(streak_surf, (40, 120))
            score_surf = font.render(f'Score: {score_manager.get_score()}', True, (255,255,0))
            screen.blit(score_surf, (40, 100))
            if feedback:
                fb_surface = font.render(feedback, True, feedback_color)
                screen.blit(fb_surface, (screen.get_width()//2 - fb_surface.get_width()//2, 650))
            pygame.display.flip()
            if selected_btn is not None:
                pygame.time.wait(2200)
                if correct_clicked:
                    streak += 1
                    running = False
                elif lives <= 0:
                    return {'passed': False}
                feedback = ''
                selected_btn = None
        if streak >= required_streak:
            return {'passed': True}

class MatchBox:
    """
    Represents a box that can be matched in the threat-defense game.
    Each box can be a threat or a countermeasure and can be locked or highlighted.
    """
    def __init__(self, rect, text, kind, idx):
        self.rect = rect
        self.text = text
        self.kind = kind  # 'threat' or 'counter'
        self.idx = idx
        self.locked = False
        self.highlight = None  # None, 'green', 'red'
    def draw(self, screen, font):
        """
        Draws the match box on the screen.
        Args:
            screen (pygame.Surface): The game window surface.
            font (pygame.font.Font): The font to use for rendering text.
        """
        color = (30, 40, 60)
        if self.locked:
            color = (57, 255, 20)  # Green for locked (matched)
        elif self.highlight == 'green':
            color = (120, 255, 120)  # Light green for correct selection
        elif self.highlight == 'red':
            color = (255, 60, 60)  # Red for incorrect selection
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        label = font.render(self.text, True, (255,255,255))
        label_rect = label.get_rect(center=self.rect.center)
        screen.blit(label, label_rect)


def level4_match_threats(screen, score_manager):
    """
    Handles the threat-defense matching game.
    The player must match each cyber threat to its correct countermeasure within a time limit.
    Args:
        screen (pygame.Surface): The game window surface.
        score_manager (ScoreManager): Manages the player's score.
    Returns:
        dict: {'passed': bool}
    """
    import time
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Level.mp3')
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f'Audio error: {e}')
    theme = get_theme()
    BG_COLOR = theme['BG_COLOR']
    TITLE_COLOR = theme['TITLE_COLOR']
    font = pygame.font.SysFont('arial', 28)
    box_font = pygame.font.SysFont('arial', 22)
    title_font = pygame.font.SysFont('arial', 36, bold=True)
    scenario_font = pygame.font.SysFont('arial', 26, bold=True)
    scenario_text = 'You’re helping your friend secure their laptop match threats to solutions'
    cyber_font = pygame.font.SysFont('consolas', 38, bold=True)
    # Play scenario text sound effect before typewriter intro
    try:
        sound = pygame.mixer.Sound('Text SOUND EFFECT.mp3')
        sound.play()
    except Exception as e:
        print(f'Sound effect error: {e}')
    typewriter_effect(screen, scenario_text, cyber_font, (57,255,20), (0,0,0), duration=5.0)
    pygame.time.wait(1500)

    # Define threats and their countermeasures
    threats = [
        'Phishing',
        'Malware',
        'Weak Passwords',
        'Public Wi-Fi Spying',
    ]
    counters = [
        'Email Filters / Verify Sender',
        'Install Antivirus Software',
        'Use Strong, Unique Passwords',
        'Use a VPN',
    ]
    pairs = {0:0, 1:1, 2:2, 3:3}  # Mapping of threat index to counter index
    import random
    counter_indices = list(range(4))
    random.shuffle(counter_indices)  # Shuffle countermeasures for variety
    left_x = 120
    right_x = 600
    y_start = 200
    y_gap = 90
    box_w, box_h = 340, 60
    threat_boxes = []
    counter_boxes = []
    for i, t in enumerate(threats):
        rect = pygame.Rect(left_x, y_start + i*y_gap, box_w, box_h)
        threat_boxes.append(MatchBox(rect, t, 'threat', i))
    for i, cidx in enumerate(counter_indices):
        rect = pygame.Rect(right_x, y_start + i*y_gap, box_w, box_h)
        counter_boxes.append(MatchBox(rect, counters[cidx], 'counter', cidx))
    selected_threat = None
    selected_counter = None
    matches = 0
    feedback = ''
    feedback_color = (255,255,255)
    running = True
    start_time = time.time()
    time_limit = 60  # seconds
    while running:
        menu_rect = pygame.Rect(30, 40, 160, 50)
        select_rect = pygame.Rect(210, 40, 220, 50)
        screen.fill(BG_COLOR)
        from ui import draw_button
        draw_button(screen, menu_rect, 'Main Menu', font, (70, 130, 180), (255,255,255))
        draw_button(screen, select_rect, 'Back to Level', font, (100, 180, 220), (255,255,255))
        # Draw title and headers
        title = title_font.render('Match the Threats with Their Defenses', True, TITLE_COLOR)
        screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 200))
        th_label = font.render('Cyber Threats', True, TITLE_COLOR)
        co_label = font.render('Countermeasures', True, TITLE_COLOR)
        screen.blit(th_label, (left_x + box_w//2 - th_label.get_width()//2, 250))
        screen.blit(co_label, (right_x + box_w//2 - co_label.get_width()//2, 250))
        # Draw timer
        elapsed = time.time() - start_time
        time_left = max(0, int(time_limit - elapsed))
        timer_surf = title_font.render(f'Time Left: {time_left}s', True, (255,80,80) if time_left <= 10 else (255,255,0) if time_left <= 20 else (57,255,20))
        screen.blit(timer_surf, (screen.get_width()//2 - timer_surf.get_width()//2, 120))
        # Draw score
        score_surf = font.render(f'Score: {score_manager.get_score()}', True, (255,255,0))
        screen.blit(score_surf, (40, 100))
        # Adjust y_start for boxes to start below headers
        y_start = 300
        for i, box in enumerate(threat_boxes):
            box.rect.y = y_start + i*y_gap
        for i, box in enumerate(counter_boxes):
            box.rect.y = y_start + i*y_gap
        # Draw all boxes
        for box in threat_boxes:
            box.draw(screen, box_font)
        for box in counter_boxes:
            box.draw(screen, box_font)
        # Draw feedback message
        if feedback:
            fb_surface = font.render(feedback, True, feedback_color)
            screen.blit(fb_surface, (screen.get_width()//2 - fb_surface.get_width()//2, 600))
        pygame.display.flip()
        # Check for time out
        if time_left <= 0:
            screen.fill(BG_COLOR)
            msg = title_font.render('Time is up! Try again.', True, (255,60,60))
            screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 320))
            pygame.display.flip()
            pygame.time.wait(2000)
            return {'passed': False}
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = pygame.mouse.get_pos()
                if menu_rect.collidepoint(pos):
                    return 'menu'
                if select_rect.collidepoint(pos):
                    return 'level_select'
                # Select threat box if none selected
                if not selected_threat:
                    for box in threat_boxes:
                        if box.rect.collidepoint(pos) and not box.locked:
                            selected_threat = box
                            box.highlight = 'green'
                # Select counter box if threat already selected
                elif not selected_counter:
                    for box in counter_boxes:
                        if box.rect.collidepoint(pos) and not box.locked:
                            selected_counter = box
                            # Check if the match is correct
                            if pairs[selected_threat.idx] == box.idx:
                                selected_threat.locked = True
                                box.locked = True
                                selected_threat.highlight = 'green'
                                box.highlight = 'green'
                                matches += 1
                                feedback = 'Correct Match!'
                                feedback_color = (60, 220, 100)
                                try:
                                    sound = pygame.mixer.Sound('correct.mp3')
                                    sound.set_volume(get_sfx_volume())
                                    sound.play()
                                except Exception as e:
                                    print(f'Sound error: {e}')
                            else:
                                selected_threat.highlight = 'red'
                                box.highlight = 'red'
                                feedback = 'Try Again!'
                                feedback_color = (220, 60, 60)
                                score_manager.deduct_points(25)
                                try:
                                    sound = pygame.mixer.Sound('answer-wrong.mp3')
                                    sound.set_volume(get_sfx_volume())
                                    sound.play()
                                except Exception as e:
                                    print(f'Sound error: {e}')
                            pygame.display.flip()
                            pygame.time.wait(1800)
                            # Reset highlights if not locked
                            for b in threat_boxes + counter_boxes:
                                if not b.locked:
                                    b.highlight = None
                            if selected_threat.locked and box.locked:
                                pass
                            else:
                                selected_threat = None
                                selected_counter = None
                            feedback = ''
                            break
                # Reset selection if both are set
                if selected_threat and selected_counter:
                    selected_threat = None
                    selected_counter = None
        # Check for win
        if matches == 4:
            elapsed = time.time() - start_time
            time_left = max(0, int(time_limit - elapsed))
            # Scoring: more time left = more points
            if time_left > 50:
                points = 100
            elif time_left > 40:
                points = 80
            elif time_left > 30:
                points = 60
            elif time_left > 20:
                points = 40
            else:
                points = 20
            score_manager.add_points(points)
            screen.fill(BG_COLOR)
            win_msg = title_font.render('All Threats Matched! Well Done!', True, (60, 220, 100))
            score_msg = font.render(f'+{points} points for speed!', True, (255,255,0))
            screen.blit(win_msg, (screen.get_width()//2 - win_msg.get_width()//2, 320))
            screen.blit(score_msg, (screen.get_width()//2 - score_msg.get_width()//2, 380))
            pygame.display.flip()
            pygame.time.wait(1800)
            return {'passed': True}

class Popup:
    """
    Represents a pop-up message that appears on the screen.
    Used in the final boss level for virus/safe popups.
    """
    def __init__(self, rect, message, is_threat, ttl):
        self.rect = rect
        self.message = message
        self.is_threat = is_threat
        self.ttl = ttl  # time to live (seconds)
        self.spawn_time = time.time()
        self.clicked = False

    def draw(self, screen, font):
        """
        Draws the pop-up message on the screen.
        Args:
            screen (pygame.Surface): The game window surface.
            font (pygame.font.Font): The font to use for rendering text.
        """
        border_color = (220, 40, 40) if self.is_threat else (60, 220, 100)
        pygame.draw.rect(screen, (30, 30, 60), self.rect, border_radius=10)
        pygame.draw.rect(screen, border_color, self.rect, 4, border_radius=10)
        msg_surf = font.render(self.message, True, (255,255,255))
        msg_rect = msg_surf.get_rect(center=self.rect.center)
        screen.blit(msg_surf, msg_rect)


def level5_cyber_invaders(screen, score_manager):
    import pygame
    import random
    from ui import draw_button, get_sfx_volume
    # Play Cyber Invaders background music
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load('Cyber Invaders.mp3')
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f'Audio error: {e}')
    # Preload laser sound effect
    try:
        laser_sound = pygame.mixer.Sound('Laser Gun.mp3')
        laser_sound.set_volume(get_sfx_volume())
    except Exception as e:
        print(f'Laser SFX error: {e}')
        laser_sound = None
    # --- Game setup ---
    WIDTH, HEIGHT = screen.get_width(), screen.get_height()
    BG_COLOR = (0, 0, 0)
    FONT = pygame.font.SysFont('arial', 32, bold=True)
    TERM_FONT = pygame.font.SysFont('arial', 28, bold=True)
    TITLE_FONT = pygame.font.SysFont('arial', 44, bold=True)
    BUTTON_FONT = pygame.font.SysFont('arial', 28, bold=True)
    # Terms
    bad_terms = [
        'Virus', 'Trojan', 'Ransomware', 'Phishing', 'Keylogger', 'DDoS', 'Spyware', 'Spoofing',
        'Brute Force Attack', 'Zero-Day', 'Worm', 'Backdoor', 'Rootkit', 'SQL Injection', 'Botnet'
    ]
    good_terms = [
        'Firewall', 'Two-Factor Authentication', 'Encryption', 'Antivirus', 'VPN', 'Strong Password',
        'Software Update', 'Secure Backup', 'CAPTCHA', 'Cybersecurity Training', 'Biometrics',
        'Security Patch', 'HTTPS', 'Security Audit', 'Whitelisting'
    ]
    all_terms = [{'text': t, 'bad': True} for t in bad_terms] + [{'text': t, 'bad': False} for t in good_terms]
    random.shuffle(all_terms)
    # Spaceship
    spaceship_img = pygame.image.load('Images/spaceship.png')
    # Scale spaceship to 60px width (maintain aspect ratio)
    scale_w = 60
    scale_h = int(spaceship_img.get_height() * (scale_w / spaceship_img.get_width()))
    spaceship_img = pygame.transform.smoothscale(spaceship_img, (scale_w, scale_h))
    ship_w, ship_h = spaceship_img.get_width(), spaceship_img.get_height()
    ship_x = WIDTH // 2 - ship_w // 2
    ship_y = HEIGHT - ship_h - 30
    ship_speed = 8
    # Lasers
    lasers = []  # Each laser is a dict: {'rect': pygame.Rect, 'speed': int}
    laser_speed = 12
    laser_color = (243, 216, 63)
    laser_w, laser_h = 4, 18
    # Falling terms
    term_speed = 2  # Slower falling speed
    term_objs = []  # Each is {'rect': pygame.Rect, 'text': str, 'bad': bool, 'alive': bool}
    term_spawn_delay = 60  # frames between spawns
    term_spawn_timer = 0
    # Game state
    lives = 3
    score = 0
    total_bad = sum(1 for t in all_terms if t['bad'])
    destroyed_bad = 0
    run = True
    clock = pygame.time.Clock()
    # Navigation buttons
    menu_rect = pygame.Rect(30, 30, 160, 50)
    select_rect = pygame.Rect(210, 30, 220, 50)
    # Main loop
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return {'nav': 'quit'}
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = pygame.mouse.get_pos()
                if menu_rect.collidepoint(pos):
                    return {'nav': 'menu'}
                if select_rect.collidepoint(pos):
                    return {'nav': 'level_select'}
        keys = pygame.key.get_pressed()
        # Move spaceship
        if keys[pygame.K_LEFT]:
            ship_x -= ship_speed
        if keys[pygame.K_RIGHT]:
            ship_x += ship_speed
        ship_x = max(0, min(WIDTH - ship_w, ship_x))
        # Shoot laser
        if keys[pygame.K_SPACE]:
            if not lasers:  # Only one laser at a time
                laser_rect = pygame.Rect(ship_x + ship_w//2 - laser_w//2, ship_y, laser_w, laser_h)
                lasers.append({'rect': laser_rect, 'speed': -laser_speed})
                if laser_sound:
                    laser_sound.set_volume(get_sfx_volume())
                    laser_sound.play()
        # Spawn terms
        if term_spawn_timer <= 0 and all_terms:
            # Grid system for columns
            num_cols = 8
            col_width = WIDTH // num_cols
            col_blocked = [False] * num_cols
            for other in term_objs:
                if other['alive']:
                    other_col = other['rect'].centerx // col_width
                    # Block column if a word is near the top (y < 100)
                    if 0 <= other_col < num_cols and other['rect'].y < 100:
                        col_blocked[other_col] = True
            available_cols = [i for i, blocked in enumerate(col_blocked) if not blocked]
            if available_cols:
                t = all_terms.pop()
                text = t['text']
                bad = t['bad']
                term_surf = TERM_FONT.render(text, True, (255,60,60) if bad else (60,255,120))
                term_rect = term_surf.get_rect()
                col = random.choice(available_cols)
                term_rect.x = col * col_width + (col_width - term_rect.width) // 2
                term_rect.y = 60  # Start below the UI
                term_objs.append({'rect': term_rect, 'text': text, 'bad': bad, 'alive': True})
                term_spawn_timer = term_spawn_delay
            else:
                # No free columns, try again next frame
                term_spawn_timer = 5
        else:
            term_spawn_timer -= 1
        # Move terms
        for term in term_objs:
            if term['alive']:
                term['rect'].y += term_speed
                if term['rect'].y > HEIGHT:
                    term['alive'] = False
                    if term['bad']:
                        lives -= 1  # Missed a bad term
        # Move lasers
        for l in lasers:
            l['rect'].y += l['speed']
        lasers = [l for l in lasers if l['rect'].y > -laser_h]
        # Check collisions
        if lasers:
            l = lasers[0]
            hit = False
            for term in term_objs:
                if term['alive'] and l['rect'].colliderect(term['rect']):
                    if term['bad']:
                        score += 100
                        destroyed_bad += 1
                        score_manager.add_points(100)
                    else:
                        lives -= 1
                        score_manager.deduct_points(50)
                    term['alive'] = False
                    hit = True
                    break
            if hit or l['rect'].y <= -laser_h:
                lasers.clear()
        # End conditions
        if destroyed_bad == total_bad or lives <= 0:
            run = False
        # Draw
        screen.fill(BG_COLOR)
        draw_button(screen, menu_rect, 'Main Menu', BUTTON_FONT, (70, 130, 180), (255,255,255))
        draw_button(screen, select_rect, 'Back to Level', BUTTON_FONT, (100, 180, 220), (255,255,255))
        title = TITLE_FONT.render('Final Boss: Cyber Invaders!', True, (255,255,255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))
        # Draw lives and score
        lives_surf = FONT.render(f'Lives: {lives}', True, (255,60,60))
        score_surf = FONT.render(f'Score: {score_manager.get_score()}', True, (255,255,0))
        # Position lives at the far right, score just to its left
        lives_x = WIDTH - lives_surf.get_width() - 40
        score_x = lives_x - score_surf.get_width() - 40
        screen.blit(score_surf, (score_x, 40))
        screen.blit(lives_surf, (lives_x, 40))
        # Draw spaceship
        screen.blit(spaceship_img, (ship_x, ship_y))
        # Draw lasers
        for l in lasers:
            pygame.draw.rect(screen, laser_color, l['rect'])
        # Draw terms
        for term in term_objs:
            if term['alive']:
                color = (255,60,60) if term['bad'] else (60,255,120)
                surf = TERM_FONT.render(term['text'], True, color)
                screen.blit(surf, term['rect'])
        pygame.display.flip()
        clock.tick(60)
    # End screen
    screen.fill(BG_COLOR)
    draw_button(screen, menu_rect, 'Main Menu', BUTTON_FONT, (70, 130, 180), (255,255,255))
    draw_button(screen, select_rect, 'Back to Level', BUTTON_FONT, (100, 180, 220), (255,255,255))
    if destroyed_bad == total_bad:
        msg = TITLE_FONT.render('All Threats Eliminated! You Win!', True, (60,220,100))
    else:
        msg = TITLE_FONT.render('Game Over! System Compromised!', True, (255,60,60))
    score_msg = FONT.render(f'Final Score: {score_manager.get_score()}', True, (255,255,0))
    screen.blit(msg, (WIDTH//2 - msg.get_width()//2, 300))
    screen.blit(score_msg, (WIDTH//2 - score_msg.get_width()//2, 370))
    pygame.display.flip()
    # Wait for user to click menu/back or timeout
    wait_time = 0
    while wait_time < 3500:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return {'nav': 'quit'}
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = pygame.mouse.get_pos()
                if menu_rect.collidepoint(pos):
                    return {'nav': 'menu'}
                if select_rect.collidepoint(pos):
                    return {'nav': 'level_select'}
        pygame.time.wait(50)
        wait_time += 50
    return {'passed': destroyed_bad == total_bad, 'score': score_manager.get_score()}

# Add a helper for glowing rectangles

def draw_glow_rect(screen, rect, color, glow_color, border_radius=10, glow_size=8):
    """
    Draws a glowing rectangle effect on the screen.
    Args:
        screen (pygame.Surface): The game window surface.
        rect (pygame.Rect): The base rectangle.
        color (tuple): The color of the rectangle.
        glow_color (tuple): The color of the glow effect.
        border_radius (int): The border radius of the rectangle.
        glow_size (int): The size of the glow effect.
    """
    glow_rect = rect.inflate(glow_size*2, glow_size*2)
    s = pygame.Surface((glow_rect.width, glow_rect.height), pygame.SRCALPHA)
    pygame.draw.rect(s, glow_color, (0,0,glow_rect.width,glow_rect.height), border_radius=border_radius+glow_size)
    screen.blit(s, (glow_rect.x, glow_rect.y))
    pygame.draw.rect(screen, color, rect, border_radius=border_radius) 