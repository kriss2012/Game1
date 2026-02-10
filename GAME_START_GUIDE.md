# Mahabharata Quest - Complete Game Start Guide

## Overview
Mahabharata Quest is a strategic board game where players control legendary heroes guiding their chariots along a sacred pilgrimage route through ancient India. Collect divine artifacts, gather precious gems and prasad (temple offerings), and engage in epic battles to determine the ultimate victor.

---

## System Requirements

### Minimum Requirements
- **Operating System**: Windows, macOS, or Linux
- **Screen Resolution**: 1600x900 or higher (recommended)
- **Python Version**: Python 3.6 or later
- **Additional Software**: Pygame library

### Recommended Requirements
- Screen Resolution: 1920x1080 or higher
- Quad-core processor
- 4GB RAM
- Modern graphics card

---

## Installation & Setup

### Step 1: Install Python 3
1. Download Python 3 from [python.org](https://www.python.org/downloads/)
2. **Important**: During installation, check the box "Add Python to PATH"
3. Verify installation by opening Command Prompt/PowerShell and typing:
   ```
   python --version
   ```
   You should see Python 3.x.x

### Step 2: Install Pygame
Open Command Prompt/PowerShell and run:
```
pip install pygame
```

### Step 3: Verify Game Files
Ensure all game files are present in the Mahabharata Quest folder:
```
✓ koxinga.py (main game file)
✓ game_map.py
✓ game_player.py
✓ mythread.py
✓ Image/ (folder with game graphics)
✓ Sound/ (folder with game audio)
✓ wqy-zenhei.ttf (font file)
```

---

## How to Start the Game

### Option 1: Using Command Prompt/PowerShell (Recommended)
1. Open Command Prompt or PowerShell
2. Navigate to the Mahabharata Quest game directory:
   ```
   cd D:\A\game\Koxinga1 - Copy
   ```
   *(Adjust path if your game folder is in a different location)*

3. Run the game:
   ```
   python koxinga.py
   ```

### Option 2: Direct File Execution
1. Navigate to the game folder in Windows Explorer
2. Right-click on `koxinga.py`
3. Select "Open with" → "Python"

### Option 3: Using an IDE
If you have an IDE installed (VS Code, PyCharm, etc.):
1. Open the `koxinga.py` file in the IDE
2. Click the "Run" button or press `F5`

---

## Game Startup Checklist

Before starting, ensure:
- [ ] Python 3 is installed and added to PATH
- [ ] Pygame is installed (`pip install pygame`)
- [ ] Screen resolution is at least 1600x900
- [ ] All game files are intact in the game folder
- [ ] You have read access to the Image/ and Sound/ folders

---

## Game Launch Troubleshooting

### Issue: "python command not found"
**Solution**: 
- Python is not installed OR not added to PATH during installation
- Download and reinstall Python, ensuring "Add Python to PATH" is checked

### Issue: "ModuleNotFoundError: No module named 'pygame'"
**Solution**:
- Pygame is not installed
- Run: `pip install pygame`
- If still failing, try: `pip3 install pygame`

### Issue: Game window is too small or misaligned
**Solution**:
- Increase your screen resolution to 1600x900 or higher
- Check your display scaling settings in Windows

### Issue: Game crashes immediately after startup
**Solution**:
- Verify all Image/ and Sound/ folders are intact
- Check that `wqy-zenhei.ttf` font file exists
- Try updating Pygame: `pip install --upgrade pygame`

### Issue: No sound in the game
**Solution**:
- This is usually not critical to gameplay
- Verify Sound/ folder exists
- Check system volume settings
- Try reinstalling Pygame

---

## Game Basics

### Gameplay Overview
1. **Players**: 2-6 players take turns
2. **Objective**: Collect treasures and resources while moving around the Formosa map
3. **Victory Condition**: First player to reach the goal with the highest score wins
4. **Turn Structure**:
   - Roll dice and move
   - Encounter events or resources
   - Resolve conflicts (if needed)
   - End turn

### Key Game Elements
- **Treasures**: Point-scoring items collected around the map
- **Resources**: Food and Gold used for ship operations and battles
- **Cannons**: Combat equipment for naval battles
- **Cards**: Action cards that modify movement and abilities
- **Docks**: Storage areas on your ship for resources

### Player Options
- **Human Players**: Controlled by mouse and keyboard
- **AI Players**: Computer-controlled opponents

---

## Controls & Interface

### Main Menu
- Click buttons to select game options
- Choose number of players (human and AI)
- Select difficulty level

### During Gameplay
- **Left Click**: Select game pieces, cards, or actions
- **Right Click**: Deselect or cancel actions
- **Mouse Movement**: Hover over elements to see descriptions
- **Confirm Button**: Click to confirm actions

### Game Board
- The map shows the sailing route around Formosa
- Your ship position displays as a colored piece
- Treasures and resources appear as icons on the map

---

## First Game Tips

### For Beginners
1. **Read the User Guide**: See `Koxinga_English_User_Guide.pdf` for detailed rules
2. **Start with AI opponents on Easy mode** to learn the mechanics
3. **Focus on collecting treasures early** - they provide consistent points
4. **Manage your resources carefully** - don't waste food and gold unnecessarily
5. **Pay attention to opponents' positions** - anticipate conflicts

### Strategy Tips
- Plan your route to maximize treasure collection
- Balance between exploring new areas and securing safe resources
- Use action cards strategically to gain advantages
- Combat should be used defensively or when you have a significant advantage
- Keep track of opponent scores to know when you're ahead

---

## Important Files & Documentation

### In-Game Documentation
- **Koxinga_English_User_Guide.pdf**: Complete official rules and gameplay guide
- **koxinga_chinese_manual.pdf**: Chinese version of the manual

### Game Files
- **koxinga.py**: Main game engine and logic
- **game_map.py**: Game board and map definitions
- **game_player.py**: Player data and mechanics
- **mythread.py**: Thread handling for game performance

### Resources
- **Image/**: All game graphics and sprites
- **Sound/**: Game audio and music
- **wqy-zenhei.ttf**: Font file for text rendering

---

## Game Differences from Jamaica

Koxinga is based on Jamaica but has key differences:

1. **Random Map**: Koxinga has a random map; Jamaica does not
2. **Dice Mechanics**: Koxinga uses one dice per turn; Jamaica uses two
3. **Treasure Cards**: Koxinga simpler system; no special negative cards
4. **Combat**: Koxinga uses 12-sided dice; Jamaica uses 6-sided
5. **Special Cards**: Koxinga has "minus" movement cards instead of "backward" cards
6. **Auto-Drop**: Koxinga automatically drops items when ship is full

---

## Getting Help

### In-Game Help
- Check the status messages at the bottom of the screen
- Hover over elements for tooltips and descriptions

### External Resources
1. **Official User Guide**: Koxinga_English_User_Guide.pdf
2. **Manual (Chinese)**: koxinga_chinese_manual.pdf

### If Problems Persist
1. Verify Python version: `python --version`
2. Check Pygame version: `pip show pygame`
3. Review error messages carefully for clues
4. Ensure all dependencies are properly installed
5. Try reinstalling Pygame with: `pip install --upgrade pygame`

---

## Quick Start Summary

```
1. Install Python 3 (add to PATH)
2. Install Pygame: pip install pygame
3. Verify screen resolution is 1600x900+
4. Open Command Prompt
5. Navigate to game folder: cd D:\A\game\Koxinga
6. Run game: python koxinga.py
7. Select game options and start playing!
```

---

## Additional Notes

### Performance
- The game uses threading for smooth performance
- If experiencing lag, close other applications
- Update your graphics drivers for better compatibility

### Compatibility
- Game is developed in Python 3 with Pygame
- Works on Windows, macOS, and Linux
- Requires display scaled at 96 DPI or standard scaling

### Saving & Loading
- Check the game menu for save/load options
- Game state may be maintained during gameplay

---

**Enjoy your game of Koxinga!** 🎮

*Last Updated: February 2026*
*For detailed game rules, see Koxinga_English_User_Guide.pdf*
