# MYTHOLOGICAL GAME SYSTEM - QUICK REFERENCE

## Hero Color Map
```
Player 0 → Arjun         (0, 0, 174)       Dark Blue - Divine Archer
Player 1 → Krishna       (1, 98, 1)        Deep Green - Divine Charioteer  
Player 2 → Bhima         (197, 197, 37)    Gold/Yellow - Mighty Warrior
Player 3 → Nakul         (192, 2, 1)       Warrior Red - Horse Master
Player 4 → Sahadeva      (189, 113, 1)     Bronze - Strategist
Player 5 → Draupadi      (140, 184, 229)   Light Blue - Queen of Courage
```

## Divine Weapons (Astras)
```
Gandiva Bow          → Arjun's legendary bow (infinite arrows)
Sudarshan Chakra     → Krishna's divine disc (spinning weapon)
Gada                 → Bhima's unbreakable mace
Twin Swords          → Nakul's swift blades
Curved Sword         → Sahadeva's precision weapon
Divine Robes         → Draupadi's symbol of resilience
```

## Sacred Resources
```
Type 1: Prasad       → Temple blessings, spiritual sustenance
Type 2: Gems         → Worldly wealth, material prosperity
Type 3: Divine_Weapon → Combat power, martial strength
```

## Sacred Locations (Pilgrimage Route)
```
0: Hastinapur        → Sacred Gateway (Start/End)
1: Mathura           → Krishna's Birthplace
2: Kurukshetra       → The Great Battlefield
3: Ujjayini          → Ancient City of Learning
4: Varanasi          → City of Temples
5: Himalayas         → Sacred Mountains
6: Return_Hastinapur → Homecoming Victory
```

## Game Modes
```
0: Idle
1: Moving
2: Suspend
3: Roll Destiny Dice
4: Swap Card
5: Finish Step
6: Handle Step
7: Fight/Combat
8: End Fight (Exchange)
9: End Turn
```

## Tile Types
```
0: Empty Pathway     → Blessed journey, no cost
1: Divine Treasure   → Karmically earned blessing
2: Gem Tax           → Sacred tax (wisdom cost)
3: Prasad Offering   → Temple offering (spiritual practice)
```

## Combat System
```
Destiny Dice Range: 0-11 (Represents cosmic fate)
Divine Weapons: 0-30 (Combat multiplier)
Combat Score = Destiny Dice + Divine Weapons
Winner: Highest score (11 on dice = automatic win)
Draw: Equal scores
```

## Hero Special Abilities
```
Arjun:     +2 Combat (Superior Archery)
Krishna:   +3 Wisdom (Divine Wisdom)
Bhima:     +3 Strength (Immense Strength)
Nakul:     +2 Speed (Swift Movement)
Sahadeva:  +2 Strategy (Strategic Insight)
Draupadi:  +2 Resilience (Unbreakable Spirit)
```

## Code Import Examples
```python
# Import hero system
from mahabharata_heroes import (
    Hero, HeroClass, 
    create_hero_for_player, 
    SacredLocation, SACRED_LOCATIONS
)

# Create hero for player
hero = create_hero_for_player(0)  # Arjun
print(hero.divine_weapon)         # "Gandiva Bow"

# Access sacred location
loc_info = SACRED_LOCATIONS[SacredLocation.KURUKSHETRA]
print(loc_info["name"])           # "Kurukshetra"

# Use player methods
player.reset_turn()               # Clean turn start
power = player.get_combat_power() # Combat strength
artifacts = player.get_artifact_count()  # Divine artifacts
```

## Game Phases
```
DAY PHASE (dice_value1)
- Clear decision-making
- Outer path strategic choices
- Directional clarity

NIGHT PHASE (dice_value2)
- Mystery and fate
- Inner path spiritual growth
- Transformed choices
```

## Resource Management
```
Dock Slots: 5 per player
- Can hold 5 sacred resource stacks
- Resources: Prasad, Gems, Divine Weapons
- Full dock requires swapping

Treasures: 10 slots
- Slot 0: Prasad treasure (base resource 1)
- Slot 1: Gems treasure (base resource 2)
- Slots 2-9: Divine artifacts (7-point treasures)
```

## Scoring System
```
Final Score = Gold Score + Location Score + Artifact Score

Gold Score:        Total gems collected
Location Score:    +15 for goal completion, -5 for early exit
Artifact Score:    Sum of artifact point values (2-9 points each)

Winner: Highest total score
```

## File Structure
```
mahabharata_heroes.py      → Hero definitions, locations, abilities
game_player.py             → Player class with enhanced methods
game_map.py                → Map tile with mythological context
koxinga.py                 → Main game (improved organization)
mythread.py                → Threading (unchanged)
mysetup.py                 → Setup/builds (unchanged)
```

## State Management
```
Player States:
- IsAI: 0=Human, 1=Computer
- mode: Current game mode (0-9)
- forward: 1=forward on path, 0=backward
- goal_game: 1=reached destination

Combat States:
- fight_dice: Current dice roll (0-11) or "max"
- fight_cannon: Deployed divine weapons (0-30)
- fight_score: Combat total
- fight_solution: "win", "draw", or ""
```

## Key Functions Usage
```python
# Hero system
hero = Hero(HeroClass.ARJUN)
hero.get_description()           # Full hero info
hero.get_display_name()          # Formatted name

# Player enhancements
player.get_total_resources()     # Sum of resources
player.get_combat_power()        # Dice + weapons
player.get_artifact_count()      # Divine artifacts
player.reset_turn()              # Clean state

# Map enhancements
tile.get_description()           # Tile type name
tile.get_challenge_text()        # Encounter narrative
```

## Constants (from koxinga.py)
```python
total_card_num = 10              # Blessed cards in deck
dock_num = 5                     # Resource inventory slots
treasure_num = 10               # Total artifact slots
player_num = 6                  # Number of heroes
map_block_num = 71              # Total map tiles

screen_width = 1600             # Display resolution
screen_height = 900
```

## Next Steps for Development
1. Implement hero-specific abilities in combat
2. Add location-based events and challenges
3. Create boss battles at sacred sites
4. Develop artifact crafting mechanics
5. Add narrative callbacks for story moments
6. Implement hero synergy bonuses

---

**Last Updated:** February 10, 2026
**For Quick Reference During Development**
