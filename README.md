# CyberSec Training Game

A Year 12 Software Engineering Major Project by Arjav Jain (2025)

## Summary
CyberSec Training Game is an interactive educational game built with Python and Pygame. Designed for high school students, it teaches essential cybersecurity concepts through engaging, scenario-based levels and a final boss challenge inspired by Space Invaders. The game aims to make learning about digital safety fun, practical and memorable.

---

## Features
- **Main Menu** with Start, Instructions, Scores and Settings
- **Level Select** with unlockable progression
- **5 Unique Levels:**
  1. **Spot Phishing Emails** – Identify suspicious emails
  2. **Create a Secure Password** – Learn and practice strong password creation
  3. **Avoid Malware** – Navigate a fake download site and avoid traps
  4. **Match Threats to Countermeasures** – Pair cyber threats with their defenses
  5. **Final Boss: Virus Defense** – Space Invaders-style shooter (shoot scams, avoid safe terms)
- **Scoring System** with speed bonuses and penalties for mistakes
- **Lives/Health System** in challenge levels
- **Scenario Intros** with typewriter effect
- **Sound Effects and Music** for feedback and immersion
- **Theme/Color Modes** (Light, Dark, Hacker)
- **Settings** for music/SFX volume and theme
- **Resettable Scores** and confirmation dialogs
- **Comprehensive UI** with glowing effects and accessible navigation

---

## Learning Objectives
- Recognise phishing and social engineering tactics
- Understand and create strong passwords
- Identify safe vs. unsafe links and downloads
- Match common cyber threats to their countermeasures
- Practice digital safety in simulated scenarios
- Develop quick decision-making skills under pressure

---

## Technologies Used
- **Python 3**
- **Pygame** (graphics, sound, input handling)
- Object-Oriented Programming (OOP)
- Modular code structure

---

## How to Run the Game
1. **Install Python 3** (if not already installed)
2. **Install Pygame**:
   ```bash
   pip install pygame
   ```
3. **Download or clone this repository**
4. **Run the game**:
   ```bash
   python main.py
   ```

---

## How to Use the Application

1. **Launch the Game:**
   - Run the game using the instructions below. The main menu will appear.
2. **Main Menu Navigation:**
   - **Start Game:** Begin your cybersecurity adventure. The game starts with a cutscene introducing the story and concepts.
   - **Instructions:** Read detailed gameplay instructions and tips for each level.
   - **View Scores:** See your scores for each level and your total score. You can also reset your scores here.
   - **Settings:** Adjust music and sound effects volume switch between Light, Dark and Hacker themes.
3. **Level Progression:**
   - Levels are unlocked sequentially. Complete a level to unlock the next.
   - Each level has unique gameplay and objectives. Read the scenario intro before starting.
4. **Gameplay Controls:**
   - Use your mouse to select answers, click buttons and navigate menus.
   - For the final boss (Virus Defense), use the LEFT/RIGHT arrow keys to move and SPACEBAR to shoot.
   - Use the on-screen buttons to return to the menu or level select at any time.
5. **Scoring and Feedback:**
   - Points are awarded for correct answers and quick responses. Mistakes may deduct points or lives.
   - Feedback is provided after each action to help you learn and improve.
6. **Cutscenes:**
   - Scenario cutscenes use a typewriter effect. You can skip them using the on-screen button or ESC key.

---

## Assets Used
### Sprites/Images (in `Images/`):
- `spaceship.png` – Player ship for final boss
- `San's.png`, `San's pointing right.png`, `San's Shrug.png`, `Sans Shrug.png` – Cutscene/character art

### Sounds/Music:
- `Main.Menu.mp3` – Main menu music
- `Level.mp3` – Level background music
- `Cyber Invaders.mp3` – Final boss music
- `correct.mp3` – Correct answer SFX
- `answer-wrong.mp3` – Incorrect answer SFX
- `Laser Gun.mp3` – Laser shooting SFX (final boss)
- `Text SOUND EFFECT.mp3` – Typewriter/cutscene SFX

### Fonts:
- System fonts (Arial, Consolas) via Pygame

---

## Project Folder Structure
```
CyberSecGame/
├── main.py              # Main game loop and navigation
├── levels.py            # All level logic and scoring
├── ui.py                # UI components, menus, settings
├── cutscene.py          # Cutscene and scenario intros
├── Images/              # Sprite and character images
│   ├── spaceship.png
│   ├── San's.png
│   ├── San's pointing right.png
│   ├── San's Shrug.png
│   └── Sans Shrug.png
├── Main.Menu.mp3        # Main menu music
├── Level.mp3            # Level background music
├── Cyber Invaders.mp3   # Final boss music
├── correct.mp3          # Correct answer SFX
├── answer-wrong.mp3     # Incorrect answer SFX
├── Laser Gun.mp3        # Laser SFX
├── Text SOUND EFFECT.mp3# Typewriter SFX
├── README.md            # Project documentation
└── ...                  # Other files (cache, system, etc.)
```

---

## Future Improvements
- Add more levels and scenarios (e.g., social media safety, privacy settings)
- Online leaderboard for high scores
- Save/load user progress
- More advanced cutscenes and animations
- Accessibility features (colorblind mode, keyboard navigation)
- Mobile/tablet support

---

## Author
**Arjav Jain**  
Year 12, 2025 Major Project 

---

## Detailed Installation Instructions

### Prerequisites
- **Python 3.8 or higher** must be installed. Download from [python.org](https://www.python.org/downloads/).
- **pip** (Python package manager) should be available. It comes with most Python installations.

### Step-by-Step Installation
1. **Check Python Installation:**
   - Open a terminal (Command Prompt, PowerShell or Terminal app).
   - Run:
     ```bash
     python --version
     ```
   - If you see a version number (e.g., Python 3.10.5), you’re good. If not, install Python from the link above.

2. **Check pip Installation:**
   - Run:
     ```bash
     pip --version
     ```
   - If you get an error, see [pip installation guide](https://pip.pypa.io/en/stable/installation/).

3. **Install Pygame:**
   - Run:
     ```bash
     pip install pygame
     ```
   - If you have multiple versions of Python, you may need to use `python3` and `pip3` instead.

4. **Download the Game Files:**
   - Click the green “Code” button on GitHub and select “Download ZIP,” or use:
     ```bash
     git clone <repository-url>
     ```
   - Extract the ZIP file if needed.

5. **Navigate to the Game Folder:**
   - Use the terminal to change to the game directory:
     ```bash
     cd CyberSecGame
     ```

6. **Run the Game:**
   - Start the game with:
     ```bash
     python main.py
     ```
   - If you get a `ModuleNotFoundError`, double-check that you installed Pygame and are in the correct folder.

### Notes for Mac/Linux Users
- You may need to use `python3` and `pip3` instead of `python` and `pip`.
- If you get a permissions error, try running with `python3 main.py` or check your Python installation.

---

## Help Guide & Troubleshooting

### Common Issues & Solutions

**1. Python or pip not found**
- **Error:** `python: command not found` or `pip: command not found`
- **Solution:**
  - Ensure Python is installed and added to your system PATH.
  - Restart your terminal after installing Python.
  - On Mac/Linux, try `python3` and `pip3`.

**2. Pygame not installed**
- **Error:** `ModuleNotFoundError: No module named 'pygame'`
- **Solution:**
  - Run `pip install pygame` (or `pip3 install pygame`).
  - Make sure you’re using the correct Python environment.

**3. Game won’t start or crashes immediately**
- **Possible Causes:**
  - Missing files (images, sounds, etc.)
  - Not running from the correct directory
  - Python or Pygame version mismatch
- **Solution:**
  - Ensure all files are present in the game folder.
  - Run `python main.py` from inside the `CyberSecGame` directory.
  - Check your Python and Pygame versions.

**4. Audio or graphics issues**
- **Symptoms:** No sound, music or graphical glitches
- **Solution:**
  - Make sure your system audio is working and not muted.
  - Try updating your graphics drivers.
  - If using a virtual machine or remote desktop, try running locally.

**5. Controls not working (arrow keys, spacebar, mouse)**
- **Solution:**
  - Click on the game window to ensure it is focused.
  - Make sure your keyboard and mouse are working in other applications.

### Getting More Help
- **Official Python Documentation:** https://docs.python.org/3/
- **Pygame Documentation:** https://www.pygame.org/docs/
- **Ask for help:** [Stack Overflow](https://stackoverflow.com/questions/tagged/pygame)
- **Contact:** Arjav Jain (see Author section above) 