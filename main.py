import pygame
pygame.mixer.init()
import sys
from ui import main_menu_screen, level_select_screen, instructions_screen
from levels import ScoreManager, level_template_screen, level1_spot_phishing_email, level2_create_secure_password, level3_avoid_malware, level4_match_threats, level5_cyber_invaders, get_level_scores
from cutscene import cutscene


def main():
    """
    Main entry point for the CyberSec Training Game.
    Handles the main game loop, screen navigation and game state.
    """
    pygame.init()
    # Set up the main game window
    screen = pygame.display.set_mode((1000, 750))
    pygame.display.set_caption('CyberSec Training Game')
    clock = pygame.time.Clock()
    
    # Game state variables
    current_screen = 'menu'  # Tracks which screen is currently active
    score_manager = ScoreManager()  # Manages the player's score
    running = True  # Controls the main loop
    unlocked_levels = ['level1']  # Only level 1 unlocked by default
    
    level_scores = get_level_scores()  # Tracks per-level and total scores
    
    # Main game loop
    while running:
        # Handle navigation between different screens
        if current_screen == 'menu':
            # Show the main menu and handle user selection
            next_screen = main_menu_screen(screen)
            if next_screen == 'start':
                # Show the cutscene before starting the game
                result = cutscene(screen)
                if result == 'quit':
                    running = False
                else:
                    current_screen = 'level_select'
            elif next_screen == 'instructions':
                result = instructions_screen(screen)
                if result == 'back' or result == 'quit':
                    current_screen = 'menu'
            elif next_screen == 'scores':
                from ui import scores_screen
                result = scores_screen(screen)
                if result == 'back' or result == 'quit':
                    current_screen = 'menu'
            elif next_screen == 'settings':
                current_screen = 'settings'
            elif next_screen == 'quit':
                running = False
        elif current_screen == 'settings':
            # Show the settings screen
            from ui import settings_screen
            result = settings_screen(screen)
            if result == 'back' or result == 'quit':
                current_screen = 'menu'
        elif current_screen == 'level_select':
            # Show the level select screen and handle level selection
            selected = level_select_screen(screen, unlocked_levels)
            if selected == 'back' or selected == 'quit':
                current_screen = 'menu'
            elif selected == 'level1':
                current_screen = 'level1'
            elif selected == 'level2':
                current_screen = 'level2'
            elif selected == 'level3':
                current_screen = 'level3'
            elif selected == 'level4':
                current_screen = 'level4'
            elif selected == 'level5':
                current_screen = 'level5'
        elif current_screen == 'level1':
            # Run Level 1: Spot Phishing Emails
            prev_score = score_manager.get_score()
            result = level1_spot_phishing_email(screen, score_manager)
            earned = score_manager.get_score() - prev_score
            level_scores.set_score('level1', earned)
            if result == 'quit':
                running = False
            elif result == 'menu':
                current_screen = 'menu'
            elif result == 'level_select':
                current_screen = 'level_select'
            elif result['passed']:
                # Unlock next level if passed
                if 'level2' not in unlocked_levels:
                    unlocked_levels.append('level2')
                current_screen = 'level_select'
            else:
                # Show retry message if not passed
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Try again! You need 5 correct in a row.', True, (255,255,255))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(1800)
                current_screen = 'level_select'
        elif current_screen == 'level2':
            # Run Level 2: Create a Secure Password
            prev_score = score_manager.get_score()
            result = level2_create_secure_password(screen, score_manager)
            earned = score_manager.get_score() - prev_score
            level_scores.set_score('level2', earned)
            if result == 'quit':
                running = False
            elif result == 'menu':
                current_screen = 'menu'
            elif result == 'level_select':
                current_screen = 'level_select'
            elif result['passed']:
                # Unlock next level if passed
                if 'level3' not in unlocked_levels:
                    unlocked_levels.append('level3')
                current_screen = 'level_select'
            else:
                # Show retry message if not passed
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Try again! You need 3 correct in a row.', True, (255,255,255))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(1800)
                current_screen = 'level_select'
        elif current_screen == 'level3':
            # Run Level 3: Avoid Malware
            prev_score = score_manager.get_score()
            result = level3_avoid_malware(screen, score_manager)
            earned = score_manager.get_score() - prev_score
            level_scores.set_score('level3', earned)
            if result == 'quit':
                running = False
            elif result == 'menu':
                current_screen = 'menu'
            elif result == 'level_select':
                current_screen = 'level_select'
            elif result['passed']:
                # Unlock next level if passed
                if 'level4' not in unlocked_levels:
                    unlocked_levels.append('level4')
                current_screen = 'level_select'
            else:
                # Show retry message if not passed
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Try again! Avoid the malware!', True, (255,255,255))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(1800)
                current_screen = 'level_select'
        elif current_screen == 'level4':
            # Run Level 4: Match Threats to Countermeasures
            prev_score = score_manager.get_score()
            result = level4_match_threats(screen, score_manager)
            earned = score_manager.get_score() - prev_score
            level_scores.set_score('level4', earned)
            if result == 'quit':
                running = False
            elif result == 'menu':
                current_screen = 'menu'
            elif result == 'level_select':
                current_screen = 'level_select'
            elif result['passed']:
                # Unlock final boss after level 4 is passed
                if 'level5' not in unlocked_levels:
                    unlocked_levels.append('level5')
                current_screen = 'level_select'
            else:
                # Show retry message if not passed
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Try again! Match all pairs.', True, (255,255,255))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(1800)
                current_screen = 'level_select'
        elif current_screen == 'level5':
            # Run Final Boss: Cyber Invaders
            prev_score = score_manager.get_score()
            result = level5_cyber_invaders(screen, score_manager)
            earned = score_manager.get_score() - prev_score
            level_scores.set_score('level5', earned)
            if isinstance(result, dict) and 'nav' in result:
                if result['nav'] == 'quit':
                    running = False
                elif result['nav'] == 'menu':
                    current_screen = 'menu'
                elif result['nav'] == 'level_select':
                    current_screen = 'level_select'
            elif result.get('passed'):
                # Show final congratulations message after beating the boss
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Congratulations! You finished all levels!', True, (60,220,100))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(2200)
                current_screen = 'menu'
            else:
                # Show retry message if not passed
                font = pygame.font.SysFont('arial', 32)
                screen.fill((30,30,60))
                msg = font.render('Try again! Stop all the threats!', True, (255,60,60))
                screen.blit(msg, (screen.get_width()//2 - msg.get_width()//2, 250))
                pygame.display.flip()
                pygame.time.wait(1800)
                current_screen = 'level_select'
        else:
            # Fallback: exit if screen state is invalid
            running = False
        clock.tick(60)  # Limit frame rate for smoothness
    pygame.quit()
    sys.exit()

# Run the game if this file is executed directly
if __name__ == '__main__':
    main()