"""
Mahabharata Heroes & Characters Module
Defines legendary heroes from the epic with their unique characteristics and abilities
"""

from enum import Enum

class HeroClass(Enum):
    """Legendary Heroes of the Mahabharata"""
    ARJUN = 0      # The Supreme Archer
    KRISHNA = 1    # The Divine Charioteer
    BHIMA = 2      # The Mighty Warrior
    NAKUL = 3      # The Horse Master
    SAHADEVA = 4   # The Strategist
    DRAUPADI = 5   # The Queen of Courage


class Hero:
    """
    Represents a legendary hero from the Mahabharata.
    Each hero possesses unique traits and divine weapons.
    """
    
    def __init__(self, hero_class):
        """
        Initialize a hero with their mythological attributes.
        
        Args:
            hero_class: HeroClass enum value representing the hero
        """
        self.hero_class = hero_class
        self.name = self._get_hero_name()
        self.epithet = self._get_epithet()
        self.divine_weapon = self._get_divine_weapon()
        self.color = self._get_color()
        self.base_ability_bonus = self._get_ability_bonus()
        
    def _get_hero_name(self):
        """Return the name of the hero"""
        names = {
            HeroClass.ARJUN: "Arjun",
            HeroClass.KRISHNA: "Krishna",
            HeroClass.BHIMA: "Bhima",
            HeroClass.NAKUL: "Nakul",
            HeroClass.SAHADEVA: "Sahadeva",
            HeroClass.DRAUPADI: "Draupadi"
        }
        return names.get(self.hero_class, "Unknown")
    
    def _get_epithet(self):
        """Return the sacred epithet/title of the hero"""
        epithets = {
            HeroClass.ARJUN: "The Supreme Archer",
            HeroClass.KRISHNA: "The Divine Charioteer",
            HeroClass.BHIMA: "The Mighty Warrior",
            HeroClass.NAKUL: "The Horse Master",
            HeroClass.SAHADEVA: "The Strategist",
            HeroClass.DRAUPADI: "The Queen of Courage"
        }
        return epithets.get(self.hero_class, "Unknown")
    
    def _get_divine_weapon(self):
        """Return the divine weapon (Astra) of the hero"""
        weapons = {
            HeroClass.ARJUN: "Gandiva Bow",      # Invincible bow with never-ending arrows
            HeroClass.KRISHNA: "Sudarshan Chakra",  # Divine spinning disc
            HeroClass.BHIMA: "Gada",              # Unbreakable mace
            HeroClass.NAKUL: "Twin Swords",       # Swift combat weapons
            HeroClass.SAHADEVA: "Curved Sword",   # Precision blade
            HeroClass.DRAUPADI: "Divine Robes"    # Symbol of resilience
        }
        return weapons.get(self.hero_class, "Sacred Weapon")
    
    def _get_color(self):
        """Return the symbolic color of the hero (RGB tuple)"""
        colors = {
            HeroClass.ARJUN: (0, 0, 174),        # Dark Blue - cosmic wisdom
            HeroClass.KRISHNA: (140, 184, 229),  # Light Blue - divinity
            HeroClass.BHIMA: (192, 2, 1),        # Red - fierce warrior
            HeroClass.NAKUL: (197, 197, 37),     # Gold - speed and precision
            HeroClass.SAHADEVA: (189, 113, 1),   # Bronze - strategic mind
            HeroClass.DRAUPADI: (255, 0, 0)      # Red/Gold - courage and dharma
        }
        return colors.get(self.hero_class, (100, 100, 100))
    
    def _get_ability_bonus(self):
        """
        Return special ability bonus unique to each hero
        This affects combat, movement, or resource gathering
        """
        bonuses = {
            HeroClass.ARJUN: {"combat_bonus": 2, "name": "Superior Archery"},      # +2 combat
            HeroClass.KRISHNA: {"wisdom_bonus": 3, "name": "Divine Wisdom"},       # +3 foresight
            HeroClass.BHIMA: {"strength_bonus": 3, "name": "Immense Strength"},    # +3 strength
            HeroClass.NAKUL: {"speed_bonus": 2, "name": "Swift Movement"},         # +2 speed
            HeroClass.SAHADEVA: {"strategy_bonus": 2, "name": "Strategic Insight"}, # +2 strategy
            HeroClass.DRAUPADI: {"resilience_bonus": 2, "name": "Unbreakable Spirit"} # +2 resilience
        }
        return bonuses.get(self.hero_class, {"generic_bonus": 1, "name": "Heroic Spirit"})
    
    def get_description(self):
        """Return a complete description of the hero"""
        return f"{self.name}, {self.epithet}\nWeapon: {self.divine_weapon}\nAbility: {self.base_ability_bonus['name']}"
    
    def get_display_name(self):
        """Return formatted name for display"""
        return f"{self.name} the {self.epithet}"


class SacredLocation(Enum):
    """Sacred pilgrimage route through ancient India"""
    HASTINAPUR = 0      # Starting point - Kingdom capital
    MATHURA = 1         # Krishna's birthplace
    KURUKSHETRA = 2     # Great battlefield
    UJJAYINI = 3        # Ancient city of learning
    VARANASI = 4        # City of temples
    HIMALAYAS = 5       # Sacred mountains
    RETURN_HASTINAPUR = 6  # Final destination


SACRED_LOCATIONS = {
    SacredLocation.HASTINAPUR: {
        "name": "Hastinapur",
        "description": "Sacred Gateway - Kingdom of the Pandavas",
        "significance": "Starting point of the divine pilgrimage"
    },
    SacredLocation.MATHURA: {
        "name": "Mathura",
        "description": "Krishna's Sacred Birthplace",
        "significance": "Divine grace and cosmic power"
    },
    SacredLocation.KURUKSHETRA: {
        "name": "Kurukshetra",
        "description": "The Great Battlefield",
        "significance": "Testing of warrior spirit and dharma"
    },
    SacredLocation.UJJAYINI: {
        "name": "Ujjayini",
        "description": "Ancient City of Learning",
        "significance": "Wisdom and knowledge gathering"
    },
    SacredLocation.VARANASI: {
        "name": "Varanasi",
        "description": "City of Temples & Enlightenment",
        "significance": "Spiritual transformation and ascension"
    },
    SacredLocation.HIMALAYAS: {
        "name": "Himalayas",
        "description": "Sacred Mountains - Abode of Gods",
        "significance": "Divine communion and ultimate destiny"
    },
    SacredLocation.RETURN_HASTINAPUR: {
        "name": "Return to Hastinapur",
        "description": "Homecoming - The Sacred Circle Complete",
        "significance": "Victory and cosmic fulfillment"
    }
}


def get_hero_by_player_id(player_id):
    """Get hero class for a specific player"""
    hero_map = {
        0: HeroClass.ARJUN,
        1: HeroClass.KRISHNA,
        2: HeroClass.BHIMA,
        3: HeroClass.NAKUL,
        4: HeroClass.SAHADEVA,
        5: HeroClass.DRAUPADI
    }
    return hero_map.get(player_id, HeroClass.ARJUN)


def create_hero_for_player(player_id):
    """Create and return a Hero object for a specific player"""
    hero_class = get_hero_by_player_id(player_id)
    return Hero(hero_class)
