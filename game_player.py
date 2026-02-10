total_card_num = 10
dock_num = 5
treasure_num = 10

class game_player():
    """
    Represents a player in the Mahabharata Sacred Pilgrimage game.
    Each player embodies a legendary hero on a divine quest.
    """
    
    def __init__(self, x_now = 0, y_now = 0, block_id = 0, next_block_id = 0, location=(0, 0), 
                 IsAI = 1, handle_done = [0, 0], steps = 0, mode = 0, direction = [0, 0], 
                 Is_Forward = 1, goal_game = 0, selected_card_value = None, 
                 marked_card = [0] * total_card_num, remain_card_num = total_card_num, 
                 show_card = 2, dock_type = [0] * dock_num, dock_value = [0] * dock_num, 
                 treasure_own = [0] * treasure_num, fight_dice = None, fight_cannon = 0, 
                 fight_score = None, fight_solution = "", fight_text = "", final_gold = 0, 
                 final_location = 0, final_treasure = 0, final_score = 0, final_win = ""):
        
        # --- Position & Movement ---
        self.x = x_now                           # Current X coordinate
        self.y = y_now                           # Current Y coordinate
        self.b_id = block_id                     # Current block ID on pilgrimage route
        self.next_id = next_block_id             # Next destination block ID
        self.loc = location                      # All block locations: [[x0,y0], [x1,y1], ...]
        
        # --- Player Control ---
        self.IsAI = IsAI                         # 1=AI player, 0=Human player
        self.handle_done = handle_done[:]        # [day_phase, night_phase] completion flags
        
        # --- Movement State ---
        self.step = steps                        # Steps remaining (positive only)
        self.mode = mode                         # Game mode: 0=idle, 1=moving, 2=suspend, 
                                                 # 3=roll_dice, 4=swap_card, 5=finish_step, 
                                                 # 6=handle_step, 7=fight, 8=end_fight, 9=end_turn
        self.dir = direction[:]                  # Direction: 0=nothing, 1=outer_path, 2=inner_path
        self.forward = Is_Forward                # 1=forward on pilgrimage, 0=backward
        self.goal_game = goal_game               # 1=reached final destination
        
        # --- Card Management ---
        self.selected_card_value = selected_card_value  # Currently selected blessed card
        self.marked_card = marked_card[:]               # Card state: 0=unused, 1=showed, 2=own
        self.remain_card_num = remain_card_num          # Blessed cards remaining in deck
        self.show_card = show_card                      # Display: 0=back_card, 1=show_card, 2=hidden
        
        # --- Divine Resources (Dock/Inventory) ---
        # Sacred Resources: 1=Prasad, 2=Gems, 3=Divine_Weapons
        self.dtype = dock_type[:]                # Resource type in each dock slot
        self.dvalue = dock_value[:]              # Resource quantity in each dock slot
        
        # --- Sacred Treasures ---
        # Index: 0=Prasad_treasure, 1=Gems_treasure, 2-9=Divine_Artifacts
        self.treasure = treasure_own[:]          # Owned treasures (0=not_owned, 1=owned)
        
        # --- Combat (Destiny Dice Battle) ---
        self.fight_dice = fight_dice             # Dice roll: None, 0-11
        self.fight_cannon = fight_cannon         # Divine weapons deployed (0-30)
        self.fight_score = fight_score           # Combat score: None, 0-40, "max"
        self.fight_solution = fight_solution     # Battle result: "", "win", "draw"
        self.fight_text = fight_text             # Display text: "", "None", "Take", "Put"
        
        # --- Final Score Calculation ---
        self.final_gold = final_gold             # Final gems score
        self.final_location = final_location     # Final pilgrimage progress score
        self.final_treasure = final_treasure     # Final divine artifacts score
        self.final_score = final_score           # Total final score
        self.final_win = final_win               # Win status: "", "Winner"
    
    def reset_turn(self):
        """Reset player state for a new turn during day/night cycle"""
        self.mode = 0
        self.selected_card_value = None
        self.show_card = 2
        self.step = 0
        self.forward = 1
    
    def get_total_resources(self):
        """Calculate total sacred resources held"""
        return sum(self.dvalue)
    
    def get_combat_power(self):
        """Calculate total combat power (dice + weapons)"""
        if self.fight_dice is None:
            return self.fight_cannon
        return self.fight_dice + self.fight_cannon
    
    def get_artifact_count(self):
        """Count number of divine artifacts owned"""
        return sum(self.treasure[2:])