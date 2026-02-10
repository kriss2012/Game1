class game_map():
    """
    Represents a sacred tile on the pilgrimage route.
    Each tile can contain divine blessings, challenges, or treasures.
    
    Types:
        0 = Empty/Sacred pathway
        1 = Divine Treasure (sacred artifacts and blessings)
        2 = Gem Tax (cost of passing through sacred site, in gems)
        3 = Prasad Cost (temple offering fee, in prasad/food)
    """
    
    def __init__(self, location=(0, 0), tile_type=0, value=0):
        """
        Initialize a sacred tile on the pilgrimage route.
        
        Args:
            location: (x, y) tuple for screen coordinates
            tile_type: Type of divine encounter (0-3)
            value: Resource cost or reward value
        """
        self.type = tile_type           # Type of tile/encounter
        self.value = value              # Numerical value (cost or count)
        self.loc = location             # Screen location (x, y)
        self.is_visited = False         # Track if hero has been to this location
        
    def get_description(self):
        """Return description of what this tile represents"""
        descriptions = {
            0: "Sacred Empty Pathway",
            1: "Divine Treasure Cache",
            2: "Gem Toll - Sacred Tax",
            3: "Prasad Offering - Temple Fee"
        }
        return descriptions.get(self.type, "Unknown Sacred Site")
    
    def get_challenge_text(self):
        """Get text describing the challenge at this location"""
        if self.type == 0:
            return "A sacred pathway blessed by the divine"
        elif self.type == 1:
            return f"A divine treasure cache! Blessed artifact obtained!"
        elif self.type == 2:
            return f"Sacred toll: {self.value} gems required for passage"
        elif self.type == 3:
            return f"Temple offering: {self.value} prasad (food) required for blessings"
        return "Unknown encounter"