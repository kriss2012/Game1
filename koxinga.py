import random
import time
from game_map import *
from game_player import *
from mythread import *
from mahabharata_heroes import *
from sys import exit

# ============================================================================
# MAHABHARATA SACRED PILGRIMAGE - Game Configuration
# ============================================================================
# This game represents the legendary heroes' divine journey through sacred
# lands of ancient India, collecting divine blessings and treasures.
# ============================================================================

# Sacred Pilgrimage Map Assets
background_image_filename = 'Image/ancient_india_map_1600x900.jpg'  # Sacred lands of ancient India
block_image = 'Image/sacred_stone_40x27.jpg'  # Sacred pathway tiles
block2_image = 'Image/sacred_stone_27x40.jpg'
block_selected_image = 'Image/sacred_stone_selected_40x27.jpg'
block2_selected_image = 'Image/sacred_stone_selected_27x40.jpg'
coin_image = 'Image/gem_14x14.gif'  # Precious gems instead of gold coins
treasure_image = 'Image/divine_artifact_30x30.gif'  # Divine artifacts (weapons, relics)
small_own_treasure_image = 'Image/divine_artifact_25x25.gif'
own_treasure_image = 'Image/divine_artifact_50x50.gif'
button1_image = 'Image/button1_100x50.gif'
start_image = 'Image/sacred_start_50x50.gif'  # Hastinapur starting point
turn0_image = 'Image/turn0_50x50.gif'
turn1_image = 'Image/turn1_50x50.gif'
turn2_image = 'Image/turn2_50x50.gif'
turn3_image = 'Image/turn3_50x50.gif'
turn4_image = 'Image/turn4_50x50.gif'
turn5_image = 'Image/turn5_50x50.gif'
roll_fight_image = 'Image/destiny_dice_50x48.gif'  # Destiny dice for battles
fight_win_image = 'Image/victory_50x48.gif'  # Victory in battle

# Sacred Resources for the Pilgrimage
prasad_image = 'Image/prasad_25x25.jpg'  # Prasad (temple offerings/blessings)
gem_image = 'Image/gem_25x25.jpg'  # Gems (wealth/prosperity)
divine_weapon_image = 'Image/divine_weapon_25x25.gif'  # Divine weapons (astras)

# Blessed Cards with Sacred Actions
move2 = 'Image/move_move_100x50.jpg'
move_weapon = 'Image/move_weapon_100x50.jpg'
weapon_move = 'Image/weapon_move_100x50.jpg'
n1_prasad = 'Image/-1_prasad_100x50.jpg'
n2_gem = 'Image/-2_gem_100x50.jpg'
prasad_n2 = 'Image/prasad_-2_100x50.jpg'
gem_n1 = 'Image/gem_-1_100x50.jpg'
prasad_gem = 'Image/prasad_gem_100x50.jpg'
gem_prasad = 'Image/gem_prasad_100x50.jpg'
weapon_weapon = 'Image/weapon_weapon_100x50.jpg'
back_move = 'Image/back_move_100x50.jpg'
move_back = 'Image/move_back_100x50.jpg'
back_card0 = 'Image/back0.png'
back_card1 = 'Image/back1.png'
back_card2 = 'Image/back2.png'
back_card3 = 'Image/back3.png'
back_card4 = 'Image/back4.png'
back_card5 = 'Image/back5.png'

# Destiny Dice Combinations (Sacred Destiny)
dice_1_2 = 'Image/die-1+2.gif'
dice_1_3 = 'Image/die-1+3.gif'
dice_1_4 = 'Image/die-1+4.gif'
dice_1_5 = 'Image/die-1+5.gif'
dice_2_1 = 'Image/die-2+1.gif'
dice_2_3 = 'Image/die-2+3.gif'
dice_2_4 = 'Image/die-2+4.gif'
dice_2_6 = 'Image/die-2+6.gif'
dice_3_1 = 'Image/die-3+1.gif'
dice_3_2 = 'Image/die-3+2.gif'
dice_3_5 = 'Image/die-3+5.gif'
dice_3_6 = 'Image/die-3+6.gif'
dice_4_1 = 'Image/die-4+1.gif'
dice_4_2 = 'Image/die-4+2.gif'
dice_4_5 = 'Image/die-4+5.gif'
dice_4_6 = 'Image/die-4+6.gif'
dice_5_1 = 'Image/die-5+1.gif'
dice_5_3 = 'Image/die-5+3.gif'
dice_5_4 = 'Image/die-5+4.gif'
dice_5_6 = 'Image/die-5+6.gif'
dice_6_2 = 'Image/die-6+2.gif'
dice_6_3 = 'Image/die-6+3.gif'
dice_6_4 = 'Image/die-6+4.gif'
dice_6_5 = 'Image/die-6+5.gif'

# Divine Weapons Sound Effect
divine_weapon_sound = 'Sound/Cannon_Fire.wav'  # Battle sound when using divine weapons

treasure_alpha = 130
turn_alpha = 130

# Load all image assets
background = pygame.image.load(background_image_filename).convert()
block = pygame.image.load(block_image).convert()
block2 = pygame.image.load(block2_image).convert()
block_sel = pygame.image.load(block_selected_image).convert()
block2_sel = pygame.image.load(block2_selected_image).convert()
coin = pygame.image.load(coin_image).convert()
treasure = pygame.image.load(treasure_image).convert()
treasure_s = pygame.image.load(small_own_treasure_image).convert()
treasure_b = pygame.image.load(own_treasure_image).convert()
button1 = pygame.image.load(button1_image).convert()
start_player = pygame.image.load(start_image).convert()
turn0 = pygame.image.load(turn0_image).convert()
turn1 = pygame.image.load(turn1_image).convert()
turn2 = pygame.image.load(turn2_image).convert()
turn3 = pygame.image.load(turn3_image).convert()
turn4 = pygame.image.load(turn4_image).convert()
turn5 = pygame.image.load(turn5_image).convert()
roll_fight = pygame.image.load(roll_fight_image).convert()
fight_win = pygame.image.load(fight_win_image).convert()

treasure_b.set_alpha(treasure_alpha)

# Load Sacred Resources
prasad = pygame.image.load(prasad_image).convert()        # Divine blessings
gem = pygame.image.load(gem_image).convert()              # Precious wealth
divine_weapon = pygame.image.load(divine_weapon_image).convert()  # Sacred weapons

# Alpha versions for transparency effects
prasad_alpha = pygame.image.load(prasad_image).convert()
gem_alpha = pygame.image.load(gem_image).convert()
divine_weapon_alpha = pygame.image.load(divine_weapon_image).convert()

# Backward compatibility aliases (maintains existing game logic)
food = prasad
gold = gem
cannon = divine_weapon
food_alpha = prasad_alpha
gold_alpha = gem_alpha
cannon_alpha = divine_weapon_alpha

# Load Blessed Cards with Sacred Actions
mv2       = pygame.image.load(move2).convert()
mv_weapon = pygame.image.load(move_weapon).convert()
weapon_mv = pygame.image.load(weapon_move).convert()
m1_prasad   = pygame.image.load(n1_prasad).convert()
m2_gem   = pygame.image.load(n2_gem).convert()
prasad_m2   = pygame.image.load(prasad_n2).convert()
gem_m1   = pygame.image.load(gem_n1).convert()
prasad_gem     = pygame.image.load(prasad_gem).convert()
gem_prasad     = pygame.image.load(gem_prasad).convert()
weapon_weapon     = pygame.image.load(weapon_weapon).convert()
back_mv   = pygame.image.load(back_move).convert()
mv_back   = pygame.image.load(move_back).convert()
back0     = pygame.image.load(back_card0).convert()
back1     = pygame.image.load(back_card1).convert()
back2     = pygame.image.load(back_card2).convert()
back3     = pygame.image.load(back_card3).convert()
back4     = pygame.image.load(back_card4).convert()
back5     = pygame.image.load(back_card5).convert()

# Load Destiny Dice images
di_1_2 = pygame.image.load(dice_1_2).convert()
di_1_3 = pygame.image.load(dice_1_3).convert()
di_1_4 = pygame.image.load(dice_1_4).convert()
di_1_5 = pygame.image.load(dice_1_5).convert()
di_2_1 = pygame.image.load(dice_2_1).convert()
di_2_3 = pygame.image.load(dice_2_3).convert()
di_2_4 = pygame.image.load(dice_2_4).convert()
di_2_6 = pygame.image.load(dice_2_6).convert()
di_3_1 = pygame.image.load(dice_3_1).convert()
di_3_2 = pygame.image.load(dice_3_2).convert()
di_3_5 = pygame.image.load(dice_3_5).convert()
di_3_6 = pygame.image.load(dice_3_6).convert()
di_4_1 = pygame.image.load(dice_4_1).convert()
di_4_2 = pygame.image.load(dice_4_2).convert()
di_4_5 = pygame.image.load(dice_4_5).convert()
di_4_6 = pygame.image.load(dice_4_6).convert()
di_5_1 = pygame.image.load(dice_5_1).convert()
di_5_3 = pygame.image.load(dice_5_3).convert()
di_5_4 = pygame.image.load(dice_5_4).convert()
di_5_6 = pygame.image.load(dice_5_6).convert()
di_6_2 = pygame.image.load(dice_6_2).convert()
di_6_3 = pygame.image.load(dice_6_3).convert()
di_6_4 = pygame.image.load(dice_6_4).convert()
di_6_5 = pygame.image.load(dice_6_5).convert()

# Night phase destiny dice (duplicate for dual day/night system)
di2_1_2 = pygame.image.load(dice_1_2).convert()
di2_1_3 = pygame.image.load(dice_1_3).convert()
di2_1_4 = pygame.image.load(dice_1_4).convert()
di2_1_5 = pygame.image.load(dice_1_5).convert()
di2_2_1 = pygame.image.load(dice_2_1).convert()
di2_2_3 = pygame.image.load(dice_2_3).convert()
di2_2_4 = pygame.image.load(dice_2_4).convert()
di2_2_6 = pygame.image.load(dice_2_6).convert()
di2_3_1 = pygame.image.load(dice_3_1).convert()
di2_3_2 = pygame.image.load(dice_3_2).convert()
di2_3_5 = pygame.image.load(dice_3_5).convert()
di2_3_6 = pygame.image.load(dice_3_6).convert()
di2_4_1 = pygame.image.load(dice_4_1).convert()
di2_4_2 = pygame.image.load(dice_4_2).convert()
di2_4_5 = pygame.image.load(dice_4_5).convert()
di2_4_6 = pygame.image.load(dice_4_6).convert()
di2_5_1 = pygame.image.load(dice_5_1).convert()
di2_5_3 = pygame.image.load(dice_5_3).convert()
di2_5_4 = pygame.image.load(dice_5_4).convert()
di2_5_6 = pygame.image.load(dice_5_6).convert()
di2_6_2 = pygame.image.load(dice_6_2).convert()
di2_6_3 = pygame.image.load(dice_6_3).convert()
di2_6_4 = pygame.image.load(dice_6_4).convert()
di2_6_5 = pygame.image.load(dice_6_5).convert()

# Backward compatibility aliases for card images
cannon_mv = weapon_mv
mv_cannon = mv_weapon
m1_food = m1_prasad
m2_gold = m2_gem
food_m2 = prasad_m2
gold_m1 = gem_m1
fd_gd = prasad_gem
gd_fd = gem_prasad
ca_ca = weapon_weapon

# Load audio - Victory sounds
cannon_fire = pygame.mixer.Sound(divine_weapon_sound)

draw_player_thread = mythread(1, screen, 0)

# ============================================================================
# GAME COLOR SCHEME - Hero Identification
# ============================================================================
# Each hero has a unique color representing their divine nature
RED = (0xff, 0, 0)
BLACK = (0, 0, 0)
Dark_Blue = (0, 0, 0xaa)
GREEN1 = (15, 96, 25)              # Sacred green - nature/life

# Hero Player Colors
P1COLOR = (0, 0, 174)              # Arjun - Divine Blue
P2COLOR = (1, 98, 1)               # Krishna - Deep Green  
P3COLOR = (197, 197, 37)           # Bhima - Gold/Yellow
P4COLOR = (192, 2, 1)              # Nakul - Warrior Red
P5COLOR = (189, 113, 1)            # Sahadeva - Bronze
P6COLOR = (140, 184, 229)          # Draupadi - Light Blue

# ============================================================================
# GAME STATE VARIABLES
# ============================================================================
end_game = 0                        # Flag: game ending sequence
cannon_not_enough = 1              # Flag: insufficient divine weapons
click_take_item = 0                # Flag: item selection in combat
inner_gap = 5                      # Spacing constant
cannon_sel = None                  # Selected divine weapon
take_sel   = None                  # Selected item to take
fight_id = None                    # Current fighter in combat

# Game progression
start_p = random.randint(0, player_num-1)  # Starting player (0-5)
turn_id = start_p                           # Current turn player

# ============================================================================
# SCREEN LAYOUT POSITIONS
# ============================================================================
fight_btn_loc  = (555, 560)        # "Fight" button position
cannon_btn_loc = (855, 560)        # "Add Weapon" button position

# Hero placement positions (6 heroes around the board)
player1_start_w = 400
player_1_3_block_start_w = player1_start_w
player_1_6_block_start_h = screen_height - block.get_height()
player_2_block_start_w = 0
player_2_5_block_start_h = int((screen_height - dock_num*block2.get_height())/2)
player_3_4_block_start_h = 0
player_4_6_block_start_w = screen_width - player1_start_w - dock_num*block.get_width()
player_5_block_start_w = screen_width - block2.get_width()

# ============================================================================
# GAME DICE STATES
# ============================================================================
dice_value1 = -1                   # Day phase destiny dice
dice_value2 = -1                   # Night phase destiny dice

# Dock item display positions for all 6 players
player_image_pos = [[[0,0], [0,0], [0,0], [0,0], [0,0]], 
                    [[0,0], [0,0], [0,0], [0,0], [0,0]], 
                    [[0,0], [0,0], [0,0], [0,0], [0,0]], 
                    [[0,0], [0,0], [0,0], [0,0], [0,0]], 
                    [[0,0], [0,0], [0,0], [0,0], [0,0]], 
                    [[0,0], [0,0], [0,0], [0,0], [0,0]]]

main_map = [0] * map_block_num
map_mark = [0] * map_block_num
player_data = [0] * player_num
treasure_card = [0] * treasure_num
# 0-based
fight_group = []

def turn_id_to_image(tid):
    if 0 == tid:
        return back0
    elif 1 == tid:
        return back1
    elif 2 == tid:
        return back2
    elif 3 == tid:
        return back3
    elif 4 == tid:
        return back4
    elif 5 == tid:
        return back5
    

def card_id_to_image(cid):
    if 0 == cid:
        return mv2
    elif 1 == cid:
        return mv_cannon
    elif 2 == cid:
        return cannon_mv
    elif 3 == cid:
        return m1_food
    elif 4 == cid:
        return m2_gold
    elif 5 == cid:
        return food_m2
    elif 6 == cid:
        return gold_m1
    elif 7 == cid:
        return fd_gd
    elif 8 == cid:
        return gd_fd
    elif 9 == cid:
        return ca_ca
    #elif 10 == cid:
    #    return back_mv
    #elif 11 == cid:
    #    return mv_back
      
# return 0 based
def pick_up_one_card(player_id):
    global player_data
    
    if 0 == player_data[player_id].remain_card_num:
        for i in range(0, total_card_num):
            if 1 == player_data[player_id].marked_card[i]:
                player_data[player_id].remain_card_num += 1
                player_data[player_id].marked_card[i] = 0
                
    index = random.randint(1, player_data[player_id].remain_card_num)
    for i in range(0, total_card_num):
        if 0 == player_data[player_id].marked_card[i]:
            index -= 1
        if 0 == index:
           player_data[player_id].marked_card[i] = 2
           player_data[player_id].remain_card_num -= 1
           return i

def index_to_image_dice1(index):
    if 0 == index:
        return di_1_2
    elif 1 == index:
        return di_1_3
    elif 2 == index:
        return di_1_4
    elif 3 == index:
        return di_1_5
    elif 4 == index:
        return di_2_1
    elif 5 == index:
        return di_2_3
    elif 6 == index:
        return di_2_4
    elif 7 == index:
        return di_2_6
    elif 8 == index:
        return di_3_1
    elif 9 == index:
        return di_3_2
    elif 10 == index:
        return di_3_5
    elif 11 == index:
        return di_3_6
    elif 12 == index:
        return di_4_1
    elif 13 == index:
        return di_4_2
    elif 14 == index:
        return di_4_5
    elif 15 == index:
        return di_4_6
    elif 16 == index:
        return di_5_1
    elif 17 == index:
        return di_5_3
    elif 18 == index:
        return di_5_4
    elif 19 == index:
        return di_5_6
    elif 20 == index:
        return di_6_2
    elif 21 == index:
        return di_6_3
    elif 22 == index:
        return di_6_4
    elif 23 == index:
        return di_6_5       

def index_to_image_dice2(index):
    if 0 == index:
        return di2_1_2
    elif 1 == index:
        return di2_1_3
    elif 2 == index:
        return di2_1_4
    elif 3 == index:
        return di2_1_5
    elif 4 == index:
        return di2_2_1
    elif 5 == index:
        return di2_2_3
    elif 6 == index:
        return di2_2_4
    elif 7 == index:
        return di2_2_6
    elif 8 == index:
        return di2_3_1
    elif 9 == index:
        return di2_3_2
    elif 10 == index:
        return di2_3_5
    elif 11 == index:
        return di2_3_6
    elif 12 == index:
        return di2_4_1
    elif 13 == index:
        return di2_4_2
    elif 14 == index:
        return di2_4_5
    elif 15 == index:
        return di2_4_6
    elif 16 == index:
        return di2_5_1
    elif 17 == index:
        return di2_5_3
    elif 18 == index:
        return di2_5_4
    elif 19 == index:
        return di2_5_6
    elif 20 == index:
        return di2_6_2
    elif 21 == index:
        return di2_6_3
    elif 22 == index:
        return di2_6_4
    elif 23 == index:
        return di2_6_5 
        
def draw_item(Surface, type, value, pos):
    (x, y) = pos
    radius = 6
    width = 2
    c_left = 7
    c_middle = 15
    c_right = 22
    c_top = 7
    c_bottom = 22
    if 1 == type:
        Surface.blit(treasure, (x, y))
    elif 2 == type:
        Surface.blit(write(str(value), Dark_Blue, 14), (x, y))
        Surface.blit(coin, (x+15, y+2))
    elif 3 == type:
        if 2 == value:
            pygame.draw.circle(Surface, Dark_Blue, (x+c_left, y+c_middle), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_right, y+c_middle), radius, width)
        elif 3 == value:
            pygame.draw.circle(Surface, Dark_Blue, (x+c_middle, y+c_top), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_left, y+c_bottom), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_right, y+c_bottom), radius, width)
        elif 4 == value:
            pygame.draw.circle(Surface, Dark_Blue, (x+c_left, y+c_top), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_right, y+c_top), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_left, y+c_bottom), radius, width)
            pygame.draw.circle(Surface, Dark_Blue, (x+c_right, y+c_bottom), radius, width)

def five_block_item_w(start_w, start_h, p_id, xa = 0, ya = 0, alpha = 255,  take_item_id = None,  take_item_value = None, take_font_size = 24):
    item_gap = 1
    font_size = 22
    #player 3, 4
    if 2 == p_id or 3 == p_id:
        font_gap_x = 0
        font_gap_y = block.get_height()+1
    #player 1, 6
    else:
        font_gap_x = 0
        font_gap_y = 0-block.get_height()-1
    
    for i in range(0, dock_num):
        b_image = dock_type_id_to_image(player_data[p_id].dtype[i])
        
        if None != b_image:            
            x = start_w + int((block.get_width()-b_image.get_width())/2) + i*block.get_width()
            y = start_h            
            
            if i == take_item_id:
                ba_image = dock_type_id_to_image_alpha(player_data[p_id].dtype[i])
                ba_image.set_alpha(alpha)
                screen.blit(ba_image, (x+item_gap+xa, y+item_gap+ya))
                screen.blit(write(str(take_item_value)+"x", RED, take_font_size), (x+font_gap_x+xa, y+font_gap_y+ya))
            else:
                value = player_data[p_id].dvalue[i]
                screen.blit(b_image, (x+item_gap, y+item_gap))
                screen.blit(write(str(value)+"x", RED, font_size), (x+font_gap_x, y+font_gap_y))
      
def five_block_item_h(start_w, start_h, p_id, xa = 0, ya = 0, alpha = 255, take_item_id = None,  take_item_value = None, take_font_size = 24):
    item_gap = 1
    font_size = 22
    #player 2
    if 1 == p_id:
        font_gap_x = block2.get_width()+1
        font_gap_y = 0
    #player 5
    else:
        font_gap_x = 0-block2.get_width()-1
        font_gap_y = 0
    for i in range(0, dock_num):
        b_image = dock_type_id_to_image(player_data[p_id].dtype[i])
        if None != b_image:            
            x = start_w
            y = start_h + int((block2.get_height()-b_image.get_height())/2) + i*block2.get_height()            
            
            if i ==  take_item_id:
                ba_image = dock_type_id_to_image(player_data[p_id].dtype[i])
                ba_image.set_alpha(alpha)
                screen.blit(ba_image, (x+item_gap+xa, y+item_gap+ya))
                screen.blit(write(str(take_item_value)+"x", RED, take_font_size), (x+font_gap_x+xa, y+font_gap_y+ya))
            else:
                value = player_data[p_id].dvalue[i]
                screen.blit(b_image, (x+item_gap, y+item_gap))
                screen.blit(write(str(value)+"x", RED, font_size), (x+font_gap_x, y+font_gap_y))

# num_of_treasure_own(t_id) won't display 0:food and 1:gold
def num_of_treasure_own(t_id):
    global treasure_num
    sum = 0
    for i in range(2, treasure_num):
        if 1 == player_data[t_id].treasure[i]:
            sum += 1
    return sum

def id_to_start_loc(id):
    if 0 == id:
        (start_w, start_h) = (player_1_3_block_start_w, player_1_6_block_start_h)
    elif 1 == id:
        (start_w, start_h) = (player_2_block_start_w, player_2_5_block_start_h)
    elif 2 == id:
        (start_w, start_h) = (player_1_3_block_start_w, player_3_4_block_start_h)
    elif 3 == id:
        (start_w, start_h) = (player_4_6_block_start_w, player_3_4_block_start_h)
    elif 4 == id:
        (start_w, start_h) = (player_5_block_start_w, player_2_5_block_start_h)
    else: # 5 == id
        (start_w, start_h) = (player_4_6_block_start_w, player_1_6_block_start_h)
    
    return (start_w, start_h)
    
def draw_fight_text(f_id, text = "Fight"):
    global player_data
    
    font_size = 14
    (start_w, start_h) = id_to_start_loc(f_id)
    
    #player 2
    if 1 == f_id:
        w = start_w + 1
        h = start_h + dock_num*block2.get_height() + inner_gap + treasure_s.get_height() + inner_gap + 1
    #player 5
    elif 4 == f_id:
        w = start_w - 10
        h = start_h + dock_num*block2.get_height() + inner_gap + treasure_s.get_height() + inner_gap + 1
    else:
        w = start_w + dock_num*block.get_width() + inner_gap + treasure_s.get_width() + inner_gap + 1
        h = start_h + 1
    
    screen.blit(write(text, RED, font_size), (w, h))
    player_data[f_id].fight_text = text

def draw_player_treasure(Surface):
    global take_sel
    
    treasure_image_pos = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
    rect_width = 2
    font_size = 22
    (MouseX, MouseY) = pygame.mouse.get_pos()
    if None != fight_id and 8 == player_data[fight_id].mode:
        put_id, take_id, status = fight_sol()
    
    for p in range(0, player_num):
        (start_w, start_h) = id_to_start_loc(p)
        
        #player 3, 4
        if 2 == p or 3 == p:
            font_gap_x = 0
            font_gap_y = block.get_height()+1
         #player 1, 6
        elif 0 == p or 5 == p:
            font_gap_x = 0
            font_gap_y = 0-block.get_height()-1
        #player 2
        elif 1 == p:
            font_gap_x = block2.get_width()+1
            font_gap_y = 0
        #player 5
        else:
            font_gap_x = 0-block2.get_width()-1
            font_gap_y = 0
        
        #player 2, 5
        if 1 == p or 4 == p:
            w = start_w + 1
            h = start_h + dock_num*block2.get_height() + inner_gap + 1
        else:
            w = start_w + dock_num*block.get_width() + inner_gap + 1
            h = start_h + 1
        
        treasure_image_pos[p] = (w, h)
        
        sum_t = num_of_treasure_own(p)
        if 0 != sum_t:
            screen.blit(treasure_s, (w, h))
            screen.blit(write(str(sum_t)+"x", RED, font_size), (w+font_gap_x, h+font_gap_y))
            
    # select treasure
    if None != fight_id:
        if 8 == player_data[fight_id].mode and 0 == status and 0 == player_data[put_id].IsAI:
            (t_x, t_y) = (treasure_image_pos[take_id][0], treasure_image_pos[take_id][1])
            if num_of_treasure_own(take_id) and t_x <= MouseX <= t_x + treasure_s.get_width() and t_y <= MouseY <= t_y + treasure_s.get_height():
                    pygame.draw.rect(Surface, RED, (t_x, t_y, treasure_s.get_width(), treasure_s.get_height()), rect_width)
                    take_sel = dock_num

# set dtype for get resource before call this function                   
def get_animation(get_dvalue, p_id, take_item_id):
    (start_w, start_h) = (player_image_pos[p_id][0][0], player_image_pos[p_id][0][1])
    fmargin = margin - 2
    
    if 0 == p_id or 5 == p_id:
        for alpha in range (256):            
            screen.blit(background, (0,0))
            draw_five_block()
            five_block_item_w(start_w, start_h, p_id, 0, 0, alpha, take_item_id, get_dvalue)
            
            pygame.display.update(start_w, screen_height - fmargin, dock_num*block.get_width(), fmargin)
    elif 1 == p_id:
        for alpha in range (256):            
            screen.blit(background, (0,0))
            draw_five_block()
            five_block_item_h(start_w, start_h, p_id, 0, 0, alpha, take_item_id, get_dvalue)
                
            pygame.display.update(start_w, start_h, fmargin, dock_num*block2.get_height())
    elif 2 == p_id or 3 == p_id:
        for alpha in range (256):            
            screen.blit(background, (0,0))
            draw_five_block()
            five_block_item_w(start_w, start_h, p_id, 0, 0, alpha, take_item_id, get_dvalue)
                
            pygame.display.update(start_w, start_h, dock_num*block.get_width(), fmargin)
    elif 4 == p_id:
        for alpha in range (256):            
            screen.blit(background, (0,0))
            draw_five_block()
            five_block_item_h(start_w, start_h, p_id, 0, 0, alpha, take_item_id, get_dvalue)
                
            pygame.display.update(screen_width - fmargin, start_h, fmargin, dock_num*block2.get_height())                    
                    
# org_value should equal or great than dest_value                    
def take_animation(org_dtype, org_dvalue, dest_dvalue, p_id, take_item_id):
    (start_w, start_h) = (player_image_pos[p_id][0][0], player_image_pos[p_id][0][1])
    item_image = dock_type_id_to_image(org_dtype)
    fmargin = margin - 2
    
    if 0 == p_id or 5 == p_id:
        for v in range(org_dvalue, dest_dvalue, -1):
            al = 0
            for yv in range (-1, (-1)*item_image.get_height(), -1):
                al += 2
                alpha = 250 - al
                
                screen.blit(background, (0,0))
                draw_five_block()
                five_block_item_w(start_w, start_h, p_id, 0, yv, alpha, take_item_id, v)
                
                pygame.display.update(start_w, screen_height - fmargin, dock_num*block.get_width(), fmargin)
    elif 1 == p_id:
        for v in range(org_dvalue, dest_dvalue, -1):
            al = 0
            for xv in range (item_image.get_width()):
                al += 2
                alpha = 250 - al
                
                screen.blit(background, (0,0))
                draw_five_block()
                five_block_item_h(start_w, start_h, p_id, xv, 0, alpha, take_item_id, v)
                
                pygame.display.update(start_w, start_h, fmargin, dock_num*block2.get_height())
    elif 2 == p_id or 3 == p_id:
        for v in range(org_dvalue, dest_dvalue, -1):
            al = 0
            for yv in range (item_image.get_height()):
                al += 2
                alpha = 250 - al
                
                screen.blit(background, (0,0))
                draw_five_block()
                five_block_item_w(start_w, start_h, p_id, 0, yv, alpha, take_item_id, v)
                
                pygame.display.update(start_w, start_h, dock_num*block.get_width(), fmargin)
    elif 4 == p_id:
        for v in range(org_dvalue, dest_dvalue, -1):
            al = 0
            for xv in range (-1, (-1)*item_image.get_width(), -1):
                al += 2
                alpha = 250 - al
                
                screen.blit(background, (0,0))
                draw_five_block()
                five_block_item_h(start_w, start_h, p_id, xv, 0, alpha, take_item_id, v)
                
                pygame.display.update(screen_width - fmargin, start_h, fmargin, dock_num*block2.get_height())
                    
# num:-1 for take all, otherwise num should be 0 or positive value        
# return None if take nothing, else return the number of take items
def take_item(p_id, dock_id, num = -1):
    global player_data
        
    take_num = 0
    
    if player_data[p_id].dvalue[dock_id] != 0:
        if -1 == num:
            take_num = player_data[p_id].dvalue[dock_id]
            take_animation(player_data[p_id].dtype[dock_id], player_data[p_id].dvalue[dock_id], 0, p_id, dock_id)
            
            player_data[p_id].dvalue[dock_id] = 0
            player_data[p_id].dtype[dock_id] = 0
        elif num >= 0:
            # take all if num > exist dock value
            if num >= player_data[p_id].dvalue[dock_id]:
                take_num = player_data[p_id].dvalue[dock_id]
                take_animation(player_data[p_id].dtype[dock_id], player_data[p_id].dvalue[dock_id], 0, p_id, dock_id)
                
                player_data[p_id].dvalue[dock_id] = 0
                player_data[p_id].dtype[dock_id] = 0
            else:
                take_num = num
                take_animation(player_data[p_id].dtype[dock_id], player_data[p_id].dvalue[dock_id], player_data[p_id].dvalue[dock_id] - num, p_id, dock_id)
                
                player_data[p_id].dvalue[dock_id] -= num
        
        return take_num
            
        
def use_cannon():
    global cannon_not_enough, player_data
    # Using 1 cannon if possible
    cannon_not_enough = spend_dock_resource(3, 1, fight_id)
    if 0 == cannon_not_enough:
        player_data[fight_id].fight_cannon += 1

def draw_normal_block(b_img, p):
    global player_image_pos

    for i in range(0, dock_num):
        (x, y) = (player_image_pos[p][i][0], player_image_pos[p][i][1])
        screen.blit(b_img, (x, y))
        
def draw_five_block():
    global cannon_sel, take_sel
    
    (MouseX, MouseY) = pygame.mouse.get_pos()
    cannon_sel = None
    take_sel = None
    if None != fight_id and 8 == player_data[fight_id].mode:
        put_id, take_id, status = fight_sol()
    
    for p in range(0, player_num):
        if 1 == p or 4 == p:
            b_image = block2
        else:
            b_image = block
        
        draw_normal_block(b_image, p)
        
        if None != fight_id:
            if 7 == player_data[fight_id].mode and 0 == player_data[fight_id].IsAI:
                if 1 == fight_id or 4 == fight_id:
                    bs_image = block2_sel
                else:
                    bs_image = block_sel
                    
                for i in range(0, dock_num):
                    (f_x, f_y) = (player_image_pos[fight_id][i][0], player_image_pos[fight_id][i][1])
                    if 3 == player_data[fight_id].dtype[i] and player_data[fight_id].dvalue[i] and f_x <= MouseX <= f_x + bs_image.get_width() and f_y <= MouseY <= f_y + bs_image.get_height():
                        screen.blit(bs_image, (f_x, f_y))
                        cannon_sel = i
            elif 8 == player_data[fight_id].mode and 0 == status and 0 == player_data[put_id].IsAI:
                if 1 == take_id or 4 == take_id:
                    bs_image = block2_sel
                else:
                    bs_image = block_sel
                for i in range(0, dock_num):
                    (t_x, t_y) = (player_image_pos[take_id][i][0], player_image_pos[take_id][i][1])
                    if player_data[take_id].dvalue[i] and t_x <= MouseX <= t_x + bs_image.get_width() and t_y <= MouseY <= t_y + bs_image.get_height():
                        screen.blit(bs_image, (t_x, t_y))
                        take_sel = i

#player is 1 based, but player_image_pos is 0 based
def generate_five_block_w(start_w, start_h, b_image, player):
    for i in range(0, dock_num):
        player_image_pos[player-1][i][0] = start_w + i*b_image.get_width()
        player_image_pos[player-1][i][1] = start_h

#player is 1 based, but player_image_pos is 0 based    
def generate_five_block_h(start_w, start_h, b_image, player):
    for i in range(0, dock_num):
        player_image_pos[player-1][i][0] = start_w
        player_image_pos[player-1][i][1] = start_h + i*b_image.get_height()        
        
def draw_map(Surface):
    global main_map

    width = 2
    twidth = 1
    
    fs_text = "Sacred Gateway (Hastinapur)"
    fs_x = 1390 
    fs_y = 70
    sc_x = margin + big_block + 8*wblock + int(wblock/2) - 12
    sc_y = margin + big_block - 23
    sc_size = 22
    sc_num = 12    
 
    #outer line
    pygame.draw.line(Surface, Dark_Blue, (margin, margin), (screen_width - margin,margin), width)
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin,margin), (screen_width - margin,screen_height - margin), width)
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin,screen_height - margin), (margin,screen_height - margin), width)
    pygame.draw.line(Surface, Dark_Blue, (margin,screen_height - margin), (margin,margin), width)
    
    #inner line
    pygame.draw.line(Surface, Dark_Blue, (margin, margin+big_block), (screen_width - margin,margin+big_block), twidth)
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin-big_block,margin), (screen_width - margin-big_block,screen_height - margin), twidth)
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin,screen_height - margin - big_block), (margin,screen_height - margin - big_block), twidth)
    pygame.draw.line(Surface, Dark_Blue, (margin+big_block,screen_height - margin), (margin + big_block,margin), twidth)
    
    #top left to top right
    pygame.draw.line(Surface, Dark_Blue, (margin, margin+int(big_block/2)), (margin+big_block+wblock*2, margin+int(big_block/2)), twidth)
    pygame.draw.line(Surface, Dark_Blue, (margin+int(big_block/2), margin), (margin+int(big_block/2), margin+big_block+hblock*2), twidth)
    #first half block
    pygame.draw.line(Surface, Dark_Blue, (margin+big_block+wblock, margin), (margin+big_block+wblock,margin+int(big_block/2)), twidth)
    for i in range(0, 17):
        if 7 == i:
            pygame.draw.line(Surface, RED, (margin+big_block+(i+2)*wblock, margin), (margin+big_block+(i+2)*wblock,margin+big_block), twidth)
        else:
            pygame.draw.line(Surface, Dark_Blue, (margin+big_block+(i+2)*wblock, margin), (margin+big_block+(i+2)*wblock,margin+big_block), twidth)
        
    #top right to bottom right
    for i in range(0, 5):
        pygame.draw.line(Surface, Dark_Blue, (screen_width - margin-big_block, margin+big_block+(i+1)*hblock), (screen_width - margin,margin+big_block+(i+1)*hblock), twidth)
    #half block
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin-int(big_block/2), margin+big_block+6*hblock), (screen_width - margin,margin+big_block+6*hblock), twidth)    
    
    #bottom left to bottom right
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin-int(big_block/2), screen_height - margin), (screen_width - margin-int(big_block/2), screen_height - margin - big_block - 2*hblock), twidth)
    pygame.draw.line(Surface, Dark_Blue, (screen_width - margin, screen_height -margin - int(big_block/2)), (screen_width - margin - big_block - 2*wblock, screen_height -margin - int(big_block/2)), twidth)
    #half block
    pygame.draw.line(Surface, Dark_Blue, (margin+big_block+wblock, screen_height - margin - int(big_block/2)), (margin+big_block+wblock,screen_height - margin), twidth)
    for i in range(0, 16):
            pygame.draw.line(Surface, Dark_Blue, (margin+big_block+(i+2)*wblock, screen_height - margin - big_block), (margin+big_block+(i+2)*wblock,screen_height - margin), twidth)
    #half block
    pygame.draw.line(Surface, Dark_Blue, (margin+big_block+18*wblock, screen_height - margin - int(big_block/2)), (margin+big_block+18*wblock,screen_height - margin), twidth)
    
    #top left to button left
    pygame.draw.line(Surface, Dark_Blue, (margin, screen_height - margin - int(big_block/2)), (margin + big_block + 2*wblock, screen_height - margin - int(big_block/2)), twidth)
    pygame.draw.line(Surface, Dark_Blue, (margin + int(big_block/2), screen_height - margin), (margin + int(big_block/2), screen_height - margin - big_block - 2*hblock), twidth)
    #half block
    pygame.draw.line(Surface, Dark_Blue, (margin, margin + big_block + hblock), (margin + int(big_block/2), margin+big_block+hblock), twidth)
    for i in range(0, 4):
        pygame.draw.line(Surface, Dark_Blue, (margin, margin + big_block + (i+2)*hblock), (margin + big_block, margin+big_block+(i+2)*hblock), twidth)
    #half block
    pygame.draw.line(Surface, Dark_Blue, (margin, margin + big_block + 6*hblock), (margin + int(big_block/2), margin+big_block+6*hblock), twidth)
    
    #Display font "Sacred Gateway"
    Surface.blit(write(fs_text, (0, 0, 0), 22), (fs_x, fs_y))
    
    for sc in range(0, sc_num):
        if 0 == sc:
            Surface.blit(write('-5', RED, sc_size), (sc_x, sc_y))
        elif 11 == sc:
            Surface.blit(write('15', BLACK, sc_size), (sc_x+sc*wblock, sc_y))
        else:
            Surface.blit(write(str(sc), BLACK, sc_size), (sc_x+sc*wblock, sc_y))
            
    for i in range(1, t_end+1):
        map_type = main_map[i].type
        map_value = main_map[i].value
        map_loc = main_map[i].loc
        if map_type != 0:
            draw_item(Surface, map_type, map_value, map_loc)      

def write(msg="pygame is cool", color= (0,0,0), size = 14):
    myfont = pygame.font.Font("wqy-zenhei.ttf", size)
    mytext = myfont.render(msg, True, color)
    mytext = mytext.convert_alpha()
    return mytext 

def set_random_item(mark, low, high, type=0, value=0):
    global main_map
    index = random.randint(0, high - low)
    i = 0
    if low == high:
        if 0 == mark[low]:
            mark[low] = 1
            main_map[low].type = type
            main_map[low].value = value
    else:
        while index >= 0:
            v = low + (i % (high - low + 1))
            if 1 == mark[v]:
                i += 1
            elif 0 == index:
                mark[v] = 1
                main_map[v].type = type
                main_map[v].value = value
                index -= 1
            else:
                i += 1
                index -= 1

#player is 0 based                
def map_loc_to_player_loc(map_loc, block_id, player):
    gap = 5
    (x, y) = map_loc
    
    # right and left on the map
    # minimum width is 80
    # minimum height is 60
    # (x, y) = (25, 15)
    if (block_id >=0 and block_id <= rb_outer_start+4) or (block_id >= rb_outer_end+1 and block_id <= rb_outer_end+2) or (block_id >= lb_outer_start+4 and block_id <= l_end+4) or (block_id >= lb_outer_end+2 and block_id <= lb_outer_end+3) or (block_id >= lt_outer_end+1 and block_id <= lt_outer_end+2):
        if 0 == player:
            #(5, 5)
            return (x-piece0.get_height(), y-int(piece0.get_height()/2))
        elif 1 == player:
            #(30, 5)
            return (x+gap, y-int(piece0.get_height()/2))
        elif 2 == player:
            #(55, 5)
            return (x+2*gap+piece0.get_height(), y-int(piece0.get_height()/2))
        elif 3 == player:
            #(5, 30)
            return (x-piece0.get_height(), y+int(piece0.get_height()/2)+gap)
        elif 4 == player:
            #(30, 30)
            return (x+gap, y+int(piece0.get_height()/2)+gap)
        elif 5 == player:
            #(55, 30)
            return (x+2*gap+piece0.get_height(), y+int(piece0.get_height()/2)+gap)
        
    # top and bottom on the map
    # minimum width is 61
    # minimum height is 80
    # (x, y) = (15, 25)
    else:
        if 0 == player:
            #(5, 5)
            return (x-int(piece0.get_height()/2),y-piece0.get_height())
        elif 1 == player:
            #(5, 30)
            return (x-int(piece0.get_height()/2),y+gap)
        elif 2 == player:
            #(5, 55)
            return (x-int(piece0.get_height()/2),y+2*gap+piece0.get_height())
        elif 3 == player:
            #(30, 5)
            return (x+int(piece0.get_height()/2)+gap,y-piece0.get_height())
        elif 4 == player:
            #(30, 30)
            return (x+int(piece0.get_height()/2)+gap,y+gap)
        elif 5 == player:
            #(30, 55)
            return (x+int(piece0.get_height()/2)+gap,y+2*gap+piece0.get_height())
                
# Sacred Gateway:0
# right bock:1 ~ 5
# outer block: 6 ~ 12
# inner block: 13 ~ 15

# bottom block: 16 ~ 30
# outer block: 31 ~ 37
# inner block: 38 ~ 40

# left block: 41 ~ 43
# outer block: 44 ~ 50
# inner block: 51 ~ 53

# top block: 54 ~ 70   
def generate_map():
    global main_map
    global map_mark
    
    block_loc = [0] * map_block_num
    
    #ini main_map
    for i in range(0, map_block_num):
        main_map[i] = game_map()
        
    #ini player_data
    for i in range(0, player_num):
        player_data[i] = game_player()
    
    # right treasure
    r = random.randint(r_start, r_end)
    main_map[r].type = 1
    map_mark[r] = 1
    
    # right bottom treasure
    set_random_item(map_mark, rb_outer_start+1, rb_outer_end-1, 1)
    set_random_item(map_mark, rb_outer_start+1, rb_outer_end-1, 1)
    
    # right
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 2, 3)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 2, 5)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 4)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 4)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, r_start, rb_outer_end+inner_block_num, 3, 3)
    
    # rest of right
    for i in range(r_start, b_start):
        if 0 == map_mark[i]:
            map_mark[i] = 1
            main_map[i].type = 3
            main_map[i].value = 2
    
    # bottom treasure
    set_random_item(map_mark, b_start, b_end, 1)
    
    # bottom
    set_random_item(map_mark, b_start, b_end, 2, 3)
    set_random_item(map_mark, b_start, b_end, 2, 5)
    set_random_item(map_mark, b_start, b_end, 3, 4)
    set_random_item(map_mark, b_start, b_end, 3, 4)
    set_random_item(map_mark, b_start, b_end, 3, 3)
    set_random_item(map_mark, b_start, b_end, 3, 3)
    set_random_item(map_mark, b_start, b_end, 3, 3)
    set_random_item(map_mark, b_start, b_end, 3, 3)
    
    # rest of bottom
    for i in range(b_start, lb_outer_start):
        if 0 == map_mark[i]:
            map_mark[i] = 1
            main_map[i].type = 3
            main_map[i].value = 2
    
    # left bottom treasure
    set_random_item(map_mark, lb_outer_start+1, lb_outer_end-1, 1)
    set_random_item(map_mark, lb_outer_start+1, lb_outer_end-1, 1)
    
    # left treasure
    set_random_item(map_mark, l_start, l_end, 1)
    
    # left top treasure
    set_random_item(map_mark, lt_outer_start+1, lt_outer_end-1, 1)
    set_random_item(map_mark, lt_outer_start+1, lt_outer_end-1, 1)
    
    # left
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 2, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 2, 5)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 4)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 4)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 4)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    set_random_item(map_mark, lb_outer_start, lt_outer_end+inner_block_num, 3, 3)
    
    # rest of left
    for i in range(lb_outer_start, t_start):
        if 0 == map_mark[i]:
            map_mark[i] = 1
            main_map[i].type = 3
            main_map[i].value = 2
    
    # top treasure
    set_random_item(map_mark, t_start, t_end, 1)
    
    # top
    set_random_item(map_mark, t_start, t_end, 2, 5)
    set_random_item(map_mark, t_start, t_end, 2, 7)
    set_random_item(map_mark, t_start, t_end, 3, 4)
    set_random_item(map_mark, t_start, t_end, 3, 4)
    set_random_item(map_mark, t_start, t_end, 3, 3)
    set_random_item(map_mark, t_start, t_end, 3, 3)
    set_random_item(map_mark, t_start, t_end, 3, 3)
    set_random_item(map_mark, t_start, t_end, 3, 3)
    
    # rest of top
    for i in range(t_start, t_end+1):
        if 0 == map_mark[i]:
            map_mark[i] = 1
            main_map[i].type = 3
            main_map[i].value = 2
            
    for i in range(0, t_end+1):
        map_type = main_map[i].type
        map_value = main_map[i].value
        if 0 == i:
            main_map[i].loc = (screen_width - margin - int((big_block+item_size)/2), margin + int(big_block-item_size)/2)
        elif i >= r_start and i <= r_end:
            main_map[i].loc = (screen_width - margin - int((big_block+item_size)/2), margin+big_block+int((hblock-item_size)/2)+(i-1)*hblock)
        elif i >= rb_outer_start and i <= rb_outer_start+1:
            main_map[i].loc = (screen_width - margin - int(big_block/4) - int(item_size/2), margin+big_block+int((hblock-item_size)/2)+(i-1)*hblock)
        elif i >= rb_outer_start+2 and i <= rb_outer_start+3:
            main_map[i].loc = (screen_width - margin - int(big_block/4) - int(item_size/2), screen_height-margin-big_block+int((int(big_block/2)-item_size)/2)+(i-(rb_outer_start+2))*int(big_block/2))
        elif i == rb_outer_start+4:
            main_map[i].loc = (screen_width - margin - int(big_block/4) - int(item_size/2) - int(big_block/2), screen_height-margin-big_block+int((int(big_block/2)-item_size)/2)+int(big_block/2))
        elif i >= rb_outer_start+5 and i <= rb_outer_end:
            main_map[i].loc = (screen_width - margin - big_block - (i-(rb_outer_start+4))*wblock + int((wblock-item_size)/2), screen_height-margin-big_block+int((int(big_block/2)-item_size)/2)+int(big_block/2))
        elif i == rb_outer_end+1:
            main_map[i].loc = (screen_width-margin-int(big_block/2)-int(big_block/4)-int(item_size/2), screen_height-margin-big_block-hblock-int(item_size/2))
        elif i == rb_outer_end+2:
            main_map[i].loc = (screen_width-margin-int(big_block/2)-int(big_block/4)-int(item_size/2), screen_height-margin-int(big_block/2)-int(big_block/4)-int(item_size/2))
        elif i == rb_outer_end+3:
            main_map[i].loc = (screen_width-margin-big_block-wblock-int(item_size/2), screen_height-margin-int(big_block/2)-int(big_block/4)-int(item_size/2))
        elif i >= b_start and i <= b_end:
            main_map[i].loc = (screen_width - margin -big_block -((i-b_start+2)*wblock)- int((wblock+item_size)/2), screen_height-margin-int((big_block+item_size)/2))
        elif i >= lb_outer_start and i <= lb_outer_start+1:
            main_map[i].loc = (screen_width - margin -big_block -((i-b_start+2)*wblock)- int((wblock+item_size)/2), screen_height-margin-int(big_block/4)-int(item_size/2))
        elif i == lb_outer_start+2:
            main_map[i].loc = (margin+int(big_block/2)+int(big_block/4)-int(item_size/2), screen_height-margin-int(big_block/4)-int(item_size/2))
        elif i >= lb_outer_start+3 and i <= lb_outer_start+4:
            main_map[i].loc = (margin+int(big_block/4)-int(item_size/2), screen_height-margin-int(big_block/4)-int(item_size/2)-((i-(lb_outer_start+3))*int(big_block/2)))
        elif i >= lb_outer_start+5 and i <= lb_outer_end:
            main_map[i].loc = (margin+int(big_block/4)-int(item_size/2), screen_height-margin-big_block-((i-(lb_outer_start+5))*hblock)-int(hblock/2)-int(item_size/2))
        elif i == lb_outer_end+1:
            main_map[i].loc = (margin+big_block+wblock-int(item_size/2), screen_height-margin-int(big_block/2)-int(big_block/4)-int(item_size/2))
        elif i == lb_outer_end+2:
            main_map[i].loc = (margin+int(big_block/2)+int(big_block/4)-int(item_size/2), screen_height-margin-int(big_block/2)-int(big_block/4)-int(item_size/2))
        elif i == lb_outer_end+3:
            main_map[i].loc = (margin+int(big_block/2)+int(big_block/4)-int(item_size/2), screen_height-margin-big_block-hblock-int(item_size/2))
        elif i >= l_start and i <= l_end:
            main_map[i].loc = (margin+int(big_block/2)-int(item_size/2), screen_height-margin-big_block-((i-l_start+2)*hblock)-int(hblock/2)-int(item_size/2))
        elif i >= lt_outer_start and i <= lt_outer_start+1:
            main_map[i].loc = (margin+int(big_block/4)-int(item_size/2), screen_height-margin-big_block-((i-l_start+2)*hblock)-int(hblock/2)-int(item_size/2))
        elif i == lt_outer_start+2:
            main_map[i].loc = (margin+int(big_block/4)-int(item_size/2), margin+int(big_block/2)+int(big_block/4)-int(item_size/2))
        elif i >= lt_outer_start+3 and i <= lt_outer_start+4:
            main_map[i].loc = (margin+int(big_block/4)-int(item_size/2)+((i-(lt_outer_start+3))*int(big_block/2)), margin+int(big_block/4)-int(item_size/2))
        elif i >= lt_outer_start+5 and i <= lt_outer_end:
            main_map[i].loc = (margin+big_block+int(wblock/2)-int(item_size/2)+((i-(lt_outer_start+5))*wblock), margin+int(big_block/4)-int(item_size/2))
        elif i == lt_outer_end+1:
            main_map[i].loc = (margin+int(big_block/2)+int(big_block/4)-int(item_size/2), margin+big_block+hblock-int(item_size/2))
        elif i == lt_outer_end+2:
            main_map[i].loc = (margin+int(big_block/2)+int(big_block/4)-int(item_size/2), margin+int(big_block/2)+int(big_block/4)-int(item_size/2))
        elif i == lt_outer_end+3:
            main_map[i].loc = (margin+big_block+wblock-int(item_size/2), margin+int(big_block/2)+int(big_block/4)-int(item_size/2))
        elif i >= t_start and i <= t_end:
            main_map[i].loc = (margin+big_block+((i-t_start+2)*wblock)+int(wblock/2)-int(item_size/2), margin+int(big_block/2)-int(item_size/2))
    
    # player 0 is human
    player_data[0].IsAI = 0
    
    for p in range(0, player_num):
        for i in range(0, map_block_num):
            block_loc[i] = map_loc_to_player_loc(main_map[i].loc, i, p)
        player_data[p].loc = block_loc[:]
        (player_data[p].x, player_data[p].y) = player_data[p].loc[0]
        player_data[p].b_id = 0
        player_data[p].next_id = 0
        
    draw_player_thread.player_data = player_data

def generate_player_card():
    global player_data
    
    for i in range(0, player_num):
        pick_up_one_card(i)
        pick_up_one_card(i)
        pick_up_one_card(i)

def dock_type_id_to_image(type_id):
    if 1 == type_id:
        return prasad
    elif 2 == type_id:
        return gem
    elif 3 == type_id:
        return divine_weapon

def dock_type_id_to_image_alpha(type_id):
    if 1 == type_id:
        return prasad_alpha
    elif 2 == type_id:
        return gem_alpha
    elif 3 == type_id:
        return divine_weapon_alpha
        
def draw_dock(Surface):
    # draw dock only
    draw_five_block()
    
    # draw_dock_item:
    # player 1~6
    five_block_item_w(player_1_3_block_start_w, player_1_6_block_start_h, 0)
    five_block_item_h(player_2_block_start_w, player_2_5_block_start_h, 1)
    five_block_item_w(player_1_3_block_start_w, player_3_4_block_start_h, 2)
    five_block_item_w(player_4_6_block_start_w, player_3_4_block_start_h, 3)
    five_block_item_h(player_5_block_start_w, player_2_5_block_start_h, 4)
    five_block_item_w(player_4_6_block_start_w, player_1_6_block_start_h, 5)
    
    # draw treasure for player 1~6
    draw_player_treasure(Surface)
    
    # draw fight text
    if None != fight_id:
        if 7 == player_data[fight_id].mode:
            draw_fight_text(fight_id)
        # if take is done
        elif 8 == player_data[fight_id].mode:
            handle_fight_solution()
    
# 1 == show only. 0 == human, ai: take/put
def handle_fight_solution(show = 1):
    put_id, take_id, status = fight_sol()
    
    if 0 == status:
        p_text = "Put"
        t_text = "Take"
    elif -1 == status:
        p_text = "Draw"
        t_text = "Draw"
    elif -2 == status:
        p_text = "None"
        t_text = "Null"
        
    draw_fight_text(put_id, p_text)
    draw_fight_text(take_id, t_text)
    
    if 0 == show:
        if 0 == status:
            if 0 == player_data[put_id].IsAI and 1 == click_take_item and None != take_sel:
                if dock_num == take_sel:
                    take_treasure(put_id, take_id)
                else:
                    take_dock_item(put_id, take_id, take_sel)
                next_fight()
            elif 1 == player_data[put_id].IsAI:
                take_ai(put_id, take_id)
                next_fight()
        else:
            next_fight()

# return put_id, take_id, status
# status:
#  0: put/take 
# -1: draw
# -2: none/null
def fight_sol():
    att = fight_group[0]
    if "win" == player_data[fight_id].fight_solution:
        if [0, 0, 0, 0, 0] == player_data[att].dvalue[:] and 0 == num_of_treasure_own(att):            
            return fight_id, att, -2  
        else:
            return fight_id, att, 0
    elif "draw" == player_data[fight_id].fight_solution:
        return fight_id, att, -1
    else:
        if [0, 0, 0, 0, 0] == player_data[fight_id].dvalue[:] and 0 == num_of_treasure_own(fight_id):
            return att, fight_id, -2
        else:
            return att, fight_id, 0
                
def generate_dock():
    global player_data 
    generate_five_block_w(player_1_3_block_start_w, player_1_6_block_start_h, block, 1)
    generate_five_block_h(player_2_block_start_w, player_2_5_block_start_h, block2, 2)
    generate_five_block_w(player_1_3_block_start_w, player_3_4_block_start_h, block, 3)
    generate_five_block_w(player_4_6_block_start_w, player_3_4_block_start_h, block, 4)
    generate_five_block_h(player_5_block_start_w, player_2_5_block_start_h, block2, 5)
    generate_five_block_w(player_4_6_block_start_w, player_1_6_block_start_h, block, 6)
    for i in range(0, player_num):
        player_data[i].dtype[0] = 1
        player_data[i].dvalue[0] = 3
        player_data[i].dtype[1] = 2
        player_data[i].dvalue[1] = 3

def draw_button(Surface, loc, str, color, size = 14, image = button1):
    (mouseX, mouseY) = pygame.mouse.get_pos()
    if len(str) > 8:
        fontx = loc[0]+ 45 - int(len(str)/2*6)
    else:
        fontx = loc[0]+ 50 - int(len(str)/2*6)
    fonty = loc[1]+15
    Surface.blit(image, loc)
    if loc[0] <= mouseX <= loc[0]+image.get_width() and loc[1] <= mouseY <= loc[1]+image.get_height():
        Surface.blit(write(str, RED, size), (fontx, fonty))
    else:
        Surface.blit(write(str, color, size), (fontx, fonty))
    
def draw_show_card(p_id, is_night, showc=1):    
    gap = 20
    rect_width = 2
    
    if 1 == showc: # show card
        show_card_image = card_id_to_image(player_data[p_id].selected_card_value)
    elif 0 == showc: #show back
        show_card_image = turn_id_to_image(p_id)
    else: # won't show (2 == showc)
        return
        
    if 1 == p_id or 4 == p_id:
        show_card_image = pygame.transform.rotate(show_card_image, 270)
    
    if 0 == p_id:
        (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image.get_width(), screen_height - show_card_image.get_height())
    elif 1 == p_id:
        (start_w, start_h) = (player_2_block_start_w, player_2_5_block_start_h-gap-show_card_image.get_height())
    elif 2 == p_id:
        (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image.get_width(), player_3_4_block_start_h)
    elif 3 == p_id:
        (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image.get_width(), player_3_4_block_start_h)
    elif 4 == p_id:
        (start_w, start_h) = (screen_width - show_card_image.get_width(), player_2_5_block_start_h-gap-show_card_image.get_height())
    elif 5 == p_id:
        (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image.get_width(), screen_height - show_card_image.get_height())
    
    screen.blit(show_card_image, (start_w, start_h))
    
    if 1 == showc:
        if 1 == p_id or 4 == p_id:
            if 0 == is_night:
                pygame.draw.rect(screen, RED,  (start_w-1, start_h-1, show_card_image.get_width()+1, int(show_card_image.get_height()/2)+1),rect_width)
            else:
                pygame.draw.rect(screen, RED,  (start_w-1, start_h+int(show_card_image.get_height()/2)-1, show_card_image.get_width()+1, int(show_card_image.get_height()/2)+1),rect_width)
        else:
            if 0 == is_night:
                pygame.draw.rect(screen, RED,  (start_w-1, start_h-1, int(show_card_image.get_width()/2)+1, show_card_image.get_height()+1),rect_width)
            else:
                pygame.draw.rect(screen, RED,  (start_w+int(show_card_image.get_width()/2)-1, start_h-1, int(show_card_image.get_width()/2)+1, show_card_image.get_height()+1),rect_width)

def draw_selected_card(t_id, start, mode=6):
    global player_num, player_data, draw_player_thread
    
    
    if 0 == mode:
        return
    
    # human mode 3, 4, 5
    if 0 == player_data[t_id].IsAI and player_data[t_id].mode in [3, 4, 5]:
        for i in range(0, player_num):
            s = (start+i)%player_num
            if s == t_id:
                break
            #show back card
            draw_show_card(s, draw_player_thread.is_night, 0)
    else:
        for i in range(player_num):
            s = (start+i)%player_num
            draw_show_card(s, draw_player_thread.is_night, player_data[s].show_card)

def draw_all():            
    screen.blit(background, (0,0))
    draw_dock(screen)
    draw_map(screen)
    draw_inner_item(screen)        
    draw_player_thread.run()
    draw_start_and_turn(start_p, turn_id)
    draw_selected_card(turn_id, start_p, player_data[turn_id].mode)
    pygame.display.update()

#return 1:there is at least one goal game, 0:No one goal game
def any_goal_game():
    global player_data
    
    for i in range(0, player_num):
        if 1 == player_data[i].goal_game:
            return 1
    
    return 0
    
def next_turn():
    global turn_id, start_p, draw_player_thread, player_data, cannon_not_enough, click_take_item, cannon_sel, take_sel, fight_id, fight_group
    
    draw_all()
    time.sleep(1)
    
    if (turn_id + 1)%player_num == start_p:
        if 0 == player_data[turn_id].handle_done[0]:
            turn_id = (turn_id + 1)%player_num
        else:
            if 1 == any_goal_game():
                calc_score()
            elif 0 == draw_player_thread.is_night:
                turn_id = start_p
                draw_player_thread.is_night = 1
            else: # draw_player_thread.is_night == 1
                end_turn()
    else:
        turn_id = (turn_id + 1)%player_num
    
def calc_score():
    global player_data, end_game

    if 1 == end_game:
        return
        
    end_game = 1
    score = [0] * player_num
    
    for p in range(0, player_num):
        # calculate gold
        for i in range(0, dock_num):
            # if 2(gold)
            if 2 == player_data[p].dtype[i]:
                player_data[p].final_gold += player_data[p].dvalue[i]
        
        # calculate location score
        if 1 == player_data[p].goal_game: # b_id 0 and goal game
            player_data[p].final_location = 15
        elif 60 < player_data[p].b_id < map_block_num: # b_id 61 ~ 70
            player_data[p].final_location = player_data[p].b_id - 60
        else: # b_id <= 60
            player_data[p].final_location = -5
            
        # calculate treasure score    
        for t in range(2, treasure_num):
            if 1 == player_data[p].treasure[t]:
                player_data[p].final_treasure += t
        
        # calculate final score
        player_data[p].final_score = player_data[p].final_gold + player_data[p].final_location + player_data[p].final_treasure
        score[p] = player_data[p].final_score
        
    win_score = max(score)
    for p in range(0, player_num):
        if win_score == player_data[p].final_score:
            player_data[p].final_win = "Winner"

def turn_id_to_turn_img(t_id):
    if 0 == t_id:
        return turn0
    elif 1 == t_id:
        return turn1
    elif 2 == t_id:
        return turn2
    elif 3 == t_id:
        return turn3
    elif 4 == t_id:
        return turn4
    elif 5 == t_id:
        return turn5
            
def draw_start_and_turn(sp_id, target_id):
    s_image = start_player
   
    gap = 20
    
    
    # Simon modify 20200920
    player_num = 6
    
    for t_id in range(player_num):
    
        t_image = turn_id_to_turn_img(t_id)
        show_card_image = turn_id_to_image(t_id)
        
        if 1 == t_id or 4 == t_id:
            show_card_image = pygame.transform.rotate(show_card_image, 270)
        
        if 0 == t_id:
            (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image.get_width()-gap-s_image.get_width(), screen_height - s_image.get_height())
            (x, y) = (start_w-gap-t_image.get_width(), start_h)
        elif 1 == t_id:
            (start_w, start_h) = (player_2_block_start_w, player_2_5_block_start_h-gap-show_card_image.get_height()-gap-s_image.get_height())
            (x, y) = (start_w, start_h-gap-t_image.get_height())
        elif 2 == t_id:
            (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image.get_width()-gap-s_image.get_width(), player_3_4_block_start_h)
            (x, y) = (start_w-gap-t_image.get_width(), start_h)
        elif 3 == t_id:
            (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image.get_width()-gap-s_image.get_width(), player_3_4_block_start_h)
            (x, y) = (start_w-gap-t_image.get_width(), start_h)
        elif 4 == t_id:
            (start_w, start_h) = (screen_width - s_image.get_width(), player_2_5_block_start_h-gap-show_card_image.get_height()-gap-s_image.get_height())
            (x, y) = (start_w, start_h-gap-t_image.get_height())
        elif 5 == t_id:
            (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image.get_width()-gap-s_image.get_width(), screen_height - s_image.get_height())
            (x, y) = (start_w-gap-t_image.get_width(), start_h)
        
        if t_id == target_id:
            t_image.set_alpha(255)
        else:
            t_image.set_alpha(turn_alpha)
        screen.blit(t_image, (x, y))
    # End Simon 20200920
    
    show_card_image2 = turn_id_to_image(sp_id)
    
    if 1 == sp_id or 4 == sp_id:
        show_card_image2 = pygame.transform.rotate(show_card_image2, 270)
    
    if 0 == sp_id:
        (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image2.get_width()-gap-s_image.get_width(), screen_height - s_image.get_height())
    elif 1 == sp_id:
        (start_w, start_h) = (player_2_block_start_w, player_2_5_block_start_h-gap-show_card_image2.get_height()-gap-s_image.get_height())
    elif 2 == sp_id:
        (start_w, start_h) = (player_1_3_block_start_w-gap-show_card_image2.get_width()-gap-s_image.get_width(), player_3_4_block_start_h)
    elif 3 == sp_id:
        (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image2.get_width()-gap-s_image.get_width(), player_3_4_block_start_h)
    elif 4 == sp_id:
        (start_w, start_h) = (screen_width - s_image.get_width(), player_2_5_block_start_h-gap-show_card_image2.get_height()-gap-s_image.get_height())
    elif 5 == sp_id:
        (start_w, start_h) = (player_4_6_block_start_w-gap-show_card_image2.get_width()-gap-s_image.get_width(), screen_height - s_image.get_height())
    
    screen.blit(s_image, (start_w, start_h))
    
def draw_dice(Surface, x, y):
    
    dice_alpha = 120
    
    index1 = index_to_image_dice1(dice_value1)
    index2 = index_to_image_dice2(dice_value2)
    
    if None == index1 or None == index2:
        return
    
    if player_data[turn_id].mode in [0, 3, 4, 5]:
        index1.set_alpha(255)
        index2.set_alpha(255)
    elif 6 == player_data[turn_id].mode and 0 == all_player_mode6():
        index1.set_alpha(255)
        index2.set_alpha(255)
    elif 0 == draw_player_thread.is_night:
        index1.set_alpha(255)
        index2.set_alpha(dice_alpha)
    elif 1 == draw_player_thread.is_night:
        index1.set_alpha(dice_alpha)
        index2.set_alpha(255)
    
    Surface.blit(index1, (x, y))
    Surface.blit(index2, (x+di_1_2.get_width()+inner_gap, y))
    
    
def draw_inner_item(Surface):
    global dice_value1, dice_value2, player_data, turn_id, inner_gap, treasure_num, fight_id
    
    rect_width = 2
    
    back_card_gap = 10
    
    card_x =  margin+big_block+inner_gap
    card_y =  margin+big_block+inner_gap+di_1_2.get_height()+button1.get_height()+inner_gap
    
    treasure_x = card_x + 2*(di_1_2.get_width()+inner_gap)
    treasure_y = margin+big_block+inner_gap
    
    draw_dice(Surface, margin+big_block+inner_gap, margin+big_block+inner_gap)

    if 0 == player_data[turn_id].IsAI:
        if 3 == player_data[turn_id].mode:
            draw_button(Surface, (margin+big_block+inner_gap, margin+big_block+inner_gap+di_1_2.get_height()), "Roll", BLACK)
        elif 4 == player_data[turn_id].mode:
            draw_button(Surface, (margin+big_block+inner_gap, margin+big_block+inner_gap+di_1_2.get_height()), "Swap", BLACK)
            for i in range(0, total_card_num):
                if 2 == player_data[turn_id].marked_card[i]:
                    Surface.blit(card_id_to_image(i), (card_x, card_y))
                    (MouseX, MouseY) = pygame.mouse.get_pos()
                    if card_x <= MouseX <= card_x + mv2.get_width() and card_y <= MouseY <= card_y + mv2.get_height():
                        pygame.draw.rect(Surface, RED, (card_x, card_y, mv2.get_width(), mv2.get_height()), rect_width)
                    card_y += mv2.get_height() + inner_gap
            if None != player_data[turn_id].selected_card_value:
                draw_button(Surface, (card_x, card_y), "Finish", BLACK)
                # draw player0(human) show card
                draw_show_card(turn_id, draw_player_thread.is_night)
        elif 5 == player_data[turn_id].mode:
            for i in range(0, total_card_num):
                if 2 == player_data[turn_id].marked_card[i]:
                    Surface.blit(card_id_to_image(i), (card_x, card_y))
                    (MouseX, MouseY) = pygame.mouse.get_pos()
                    if card_x <= MouseX <= card_x + mv2.get_width() and card_y <= MouseY <= card_y + mv2.get_height():
                        pygame.draw.rect(Surface, RED, (card_x, card_y, mv2.get_width(), mv2.get_height()), rect_width)
                    card_y += mv2.get_height() + inner_gap
            if None != player_data[turn_id].selected_card_value:
                draw_button(Surface, (card_x, card_y), "Finish", BLACK)
                # draw player0(human) show card
                draw_show_card(turn_id, draw_player_thread.is_night)
                
    # draw player0(human) treasure
    sum = 0
    (x, y) = (treasure_x, treasure_y)
    for point in range(2, treasure_num):
        if 0 == player_data[0].treasure[point]:
            continue
        Surface.blit(treasure_b, (x, y))
        Surface.blit(write(str(point)+"p", RED, 42), (x, y))
        sum += 1
        if 4 == sum:
            x = treasure_x
            y = treasure_y + treasure_b.get_height() + inner_gap
        else:
            x += treasure_b.get_width() + inner_gap
            
    # draw fight situation
    if None != fight_id:
        if player_data[fight_id].mode in [7, 8, 9]:
            f_gap = 5
            font_size = 18
            f_x = treasure_x + 4*(treasure_b.get_width() + inner_gap)
            f_y = treasure_y
            
            #ID: 1-based
            top_message = u"===ID=====Destiny Dice===Divine Weapon=====Score=====Fate==="
            Surface.blit(write(str(top_message), GREEN1, font_size), (f_x, f_y))
            f_y += font_size + int(roll_fight.get_height()/2) - 5
            r_x = f_x + 112
            r_y = treasure_y + font_size + f_gap
            f_y_org = f_y
            r_y_org = r_y
            for f in fight_group:
                if f == fight_group[0]:
                    show = 0
                else:
                    show = 1
                display_fight_status(Surface, player_data[f].mode, f+1, player_data[f].fight_cannon, player_data[f].fight_dice, player_data[f].fight_score, player_data[f].fight_solution, f_x, f_y, r_x, r_y, show)
                
                r_y += roll_fight.get_height() + f_gap
                f_y = r_y + 12
                
                if 7 == player_data[f].mode:
                    break
                elif 8 == player_data[f].mode and f == fight_group[-1]:
                    att = fight_group[0]
                    display_fight_status(Surface, player_data[att].mode, att+1, player_data[att].fight_cannon, player_data[att].fight_dice, player_data[att].fight_score, player_data[att].fight_solution, f_x, f_y_org, r_x, r_y_org, 1)
                    
            # If human
            if 0 == player_data[fight_id].IsAI and 7 == player_data[fight_id].mode:
                if "win" != player_data[fight_group[0]].fight_solution:
                    draw_button(Surface, fight_btn_loc,  "Fight", BLACK)
                    draw_button(Surface, cannon_btn_loc, "Add Cannon", BLACK)
                elif 11 == player_data[fight_group[0]].fight_dice:
                    draw_button(Surface, fight_btn_loc,  "Accept", BLACK)
            if 8 == player_data[fight_id].mode:
                put_id, take_id, status = fight_sol()
                if 0 == status and 0 == player_data[put_id].IsAI:
                    draw_button(Surface, fight_btn_loc,  "Auto Take", BLACK)
                
    elif 1 == end_game:
        font_gap = 67
        font_size = 18
        f_x = treasure_x + 4*(treasure_b.get_width() + inner_gap)
        f_y = treasure_y
            
        final_message = u"===ID======Gems===Sacred Route===Divine Artifacts===Final Score===Victor==="
        Surface.blit(write(str(final_message), GREEN1, font_size), (f_x, f_y))
        f_y += font_size + int(roll_fight.get_height()/2) - 5
        for p in range(0, player_num):
            display_final_status(Surface, p+1, player_data[p].final_gold, player_data[p].final_location, player_data[p].final_treasure, player_data[p].final_score, player_data[p].final_win, font_size, f_x, f_y)
            f_y += font_gap
            
    (x, y) = (1200, 250)
    (font_x, font_y) = (x + back0.get_width() + 5, y + 5)
    font_size = 32
    for t in range(0, player_num):
        back_image = turn_id_to_image(t)
        if player_data[t].remain_card_num > 0:
            Surface.blit(back_image, (x, y))
            Surface.blit(write(str(player_data[t].remain_card_num)+"X", BLACK, font_size), (font_x, font_y))
        y += back_image.get_height() + back_card_gap
        font_y += back_image.get_height() + back_card_gap

def end_fight():
    global player_data, cannon_not_enough, click_take_item, cannon_sel, take_sel, fight_id, fight_group
    # other player back to mode 6
    for i in range(0, player_num):
        player_data[i].fight_dice = None
        player_data[i].fight_cannon = 0
        player_data[i].fight_score = None
        player_data[i].fight_solution = ""
        player_data[i].fight_text = ""
        if i == turn_id:
            continue
        if player_data[turn_id].b_id == player_data[i].b_id:
            player_data[i].mode = 6
    cannon_not_enough = 1
    click_take_item = 0
    cannon_sel = None
    take_sel   = None
    fight_id = None
    fight_group = []
    step_done(turn_id, player_data[turn_id].b_id)

# id: 1-based
def id_to_pcolor(id):
    if 1 == id:
        return P1COLOR
    elif 2 == id:
        return P2COLOR
    elif 3 == id:
        return P3COLOR
    elif 4 == id:
        return P4COLOR
    elif 5 == id:
        return P5COLOR
    else: #6 == id
        return P6COLOR

# id: 1-based
def draw_id(id, font_color, font_size, Surface, x, y):
    (r_x, r_y) = (x+15, y+2)
    Surface.blit(write(str(id), font_color, font_size), (x, y))
    pygame.draw.rect(Surface, id_to_pcolor(id), (r_x, r_y, 20, 20))
        
def display_final_status(Surface, id, gold_score, location_score, treasure_score, player_score, win_status, font_size, f_x, f_y):
    draw_id(id, Dark_Blue, font_size, Surface, f_x+25, f_y)
    Surface.blit(write("%2d"%gold_score, Dark_Blue, font_size), (f_x+125, f_y))
    Surface.blit(write("%2d"%location_score, Dark_Blue, font_size), (f_x+210, f_y))
    Surface.blit(write("%2d"%treasure_score, Dark_Blue, font_size), (f_x+310, f_y))
    Surface.blit(write("%3d"%player_score, RED, font_size), (f_x+415, f_y))
    Surface.blit(write(str(win_status), RED, font_size), (f_x+510, f_y))

# first_sol = 0, won't show. If first_sol = 1, display    
def display_fight_status(Surface, mode, id, cannon, dice=None, score=None, solution="", f_x=555, f_y=262, r_x=667, r_y=248, first_sol = 1):
        global fight_group

        font_size = 18
        
        if 7 == mode:
            draw_id(id, GREEN1, font_size, Surface, f_x+25, f_y)
            Surface.blit(write("%2d"%cannon, GREEN1, font_size), (f_x+240, f_y))
        # mode == 8, 9
        else:
            fight_roll_dice(Surface, font_size, dice, r_x, r_y)
            draw_id(id, GREEN1, font_size, Surface, f_x+25, f_y)
            Surface.blit(write("%2d"%cannon, GREEN1, font_size), (f_x+240, f_y))
            Surface.blit(write(str(score), GREEN1, font_size), (f_x+350, f_y))
            if 1 == first_sol:
                Surface.blit(write(solution, GREEN1, font_size), (f_x+455, f_y))
    
def fight_roll_dice(Surface, font_size, f_roll, x, y):
    f_x = x + 16
    f_y = y + 15
    if None == f_roll:
        return
    elif f_roll < 11:
        Surface.blit(roll_fight, (x, y))
        Surface.blit(write("%2d"%f_roll, RED, font_size), (f_x, f_y))
    # f_roll == 11
    else:
        Surface.blit(fight_win, (x, y))
                
# return 0 for OK, and 1 is NOT enough(fail)                
def spend_dock_resource(type, value, t_id):
    global player_data
    #type 1:food, 2:gold
    
    spent_value_total = 0
    
    # dvalue, index is 0 based
    dvalue = [0] * dock_num
    for i in range(0, dock_num):
        dvalue[i] = (i, player_data[t_id].dvalue[i])
        
    sorted_value = sorted(dvalue, key=lambda l:l[1])
    
    # handle spend
    for i in range(0, dock_num):
        sv = sorted_value[i]
        if type == player_data[t_id].dtype[sv[0]] and sv[1] > 0:
            if sv[1] >= (value - spent_value_total):
                take_animation(player_data[t_id].dtype[sv[0]], player_data[t_id].dvalue[sv[0]], player_data[t_id].dvalue[sv[0]] - (value - spent_value_total), t_id, sv[0])
                
                player_data[t_id].dvalue[sv[0]] -= (value - spent_value_total) 
                if 0 == player_data[t_id].dvalue[sv[0]]:
                    player_data[t_id].dtype[sv[0]] = 0
                # spent_value_total = value
                return 0
            else:
                spent_value_total += player_data[t_id].dvalue[sv[0]]
                take_animation(player_data[t_id].dtype[sv[0]], player_data[t_id].dvalue[sv[0]], 0, t_id, sv[0])
                
                player_data[t_id].dvalue[sv[0]] = 0
                player_data[t_id].dtype[sv[0]] = 0
            
    return 1

def get_dock_resource(type, value, t_id):
    global player_data
    
    # dvalue, index is 0 based
    dvalue = [0] * dock_num
    
    for i in range(0, dock_num):
        if 0 == player_data[t_id].dtype[i]:
            player_data[t_id].dtype[i] = type
            get_animation(value, t_id, i)
            player_data[t_id].dvalue[i] = value
            # dock NOT full
            return
        dvalue[i] = (i, player_data[t_id].dvalue[i])
    
    # dock full
    sorted_value = sorted(dvalue, key=lambda l:l[1])
    
    for i in range(0, dock_num):
        sv = sorted_value[i]
        if type != player_data[t_id].dtype[sv[0]]:
            take_animation(player_data[t_id].dtype[sv[0]], player_data[t_id].dvalue[sv[0]], 0, t_id, sv[0])
            player_data[t_id].dtype[sv[0]] = type
            get_animation(value, t_id, sv[0])
            player_data[t_id].dvalue[sv[0]] = value
            return
    
    # added fail

# steps is positive only, but fwd = 0 for back    
def prepare_move(steps, dir, fwd=1):
    global player_data, turn_id, draw_player_thread
    player_data[turn_id].step = steps
    player_data[turn_id].mode = 1
    player_data[turn_id].forward = fwd
    player_data[turn_id].dir[draw_player_thread.is_night] = dir

def resource_dest(dest, res, food, gold):
    global main_map
    
    r_sum = res
    total_food = food
    total_gold = gold
    
    if None == dest:
        # -1 for fail
        return -1, -1, -1
    
    if 1 == main_map[dest].type:
        #treasure
        r_sum += 7
    elif 2 == main_map[dest].type:
        r_sum -= main_map[dest].value
        total_gold -= main_map[dest].value
    elif 3 == main_map[dest].type:
        r_sum -= main_map[dest].value
        total_food -= main_map[dest].value
    
    return r_sum, total_food, total_gold
    
def handle_step(night, dir):
    global turn_id

    type, dice_point, forward = card_action(night, player_data[turn_id].selected_card_value)
    if 0 != dice_point:
        if 0 == type:
            prepare_move(dice_point, dir, forward)
        else:
            get_dock_resource(type, dice_point, turn_id)

# return type(0:move, 1:food, 2:gold, 3:cannon), dice_val(0~6), forward (1:forward, 0:back, None)
def card_action(night, s_card):
    global player_data, turn_id, dice_value1, dice_value2
    # dice_val 1~6
    dice_val = int(dice_value1/4)+1
    sid = s_card
    if 0 == night:
        if 0 == sid:
            return 0, dice_val, 1
        elif 1 == sid:
            return 0, dice_val, 1
        elif 2 == sid:
            #get cannon
            return 3, dice_val, None
        elif 3 == sid:
            return 0, dice_val-1, 1
        elif 4 == sid:
            if dice_val - 2 >= 0:
                return 0, dice_val-2, 1
            #elif dice_val - 2 < 0:
            else:
                return 0, abs(dice_val-2), 0
        elif 5 == sid:
            #get food
            return  1, dice_val, None
        elif 6 == sid:
            #get gold
            return  2, dice_val, None
        elif 7 == sid:
            #get food
            return  1, dice_val, None
        elif 8 == sid:
            #get gold
            return 2, dice_val, None
        elif 9 == sid:
            #get cannon
            return 3, dice_val, None
        else:
            print("night=0, sid=%d"%sid)
        #elif 10 == sid:
        #    return 0, dice_val, 0
        #elif 11 == sid:
        #    return 0, dice_val, 1
    else: # 1 == night
        dice_val = int(dice_value2/4)+1
        
        if 0 == sid:
            return 0, dice_val, 1
        elif 1 == sid:
            #get cannon
            return  3, dice_val, None
        elif 2 == sid:
            return 0, dice_val, 1
        elif 3 == sid:
            #get food
            return  1, dice_val, None
        elif 4 == sid:
            #get gold
            return  2, dice_val, None
        elif 5 == sid:
            if dice_val - 2 >= 0:
                return 0, dice_val - 2, 1
            #elif dice_val - 2 < 0:
            else:
                return 0, abs(dice_val - 2), 0 
        elif 6 == sid:
            return 0, dice_val - 1, 1
        elif 7 == sid:
            #get gold
            return  2, dice_val, None
        elif 8 == sid:
            #get food
            return 1, dice_val, None
        elif 9 == sid:
            #get cannon
            return 3, dice_val, None
        else:
            print("night=1, sid=%d"%sid)
        #elif 10 == sid:
        #    return 0, dice_val, 1
        #elif 11 == sid:
        #    return 0, dice_val, 0
            
def resource_ai():
    dir1 = 2
    dir2 = 2
    sdir1 = 1
    sdir2 = 1
    resource_max = 0
    total_food = 0
    total_gold = 0
    r_sum = 0
    s_card = 0
    first = 1
    org_food = 0
    org_gold = 0
    type1, dv1, fwd1 = 0, 0, 0
    type2, dv2, fwd2 = 0, 0, 0
    for i in range(0, dock_num):
        if 1 == player_data[turn_id].dtype[i]:
            org_food += player_data[turn_id].dvalue[i]
        elif 2 == player_data[turn_id].dtype[i]:
            org_gold += player_data[turn_id].dvalue[i]
    
    for c in range(0, total_card_num):
        if 2 == player_data[turn_id].marked_card[c]:
            if 1 == first:
                s_card = c
                first = 0
                
            total_food = org_food
            total_gold = org_gold
            dest = player_data[turn_id].b_id
            
            # 0 == night
            type1, dv1, fwd1 = card_action(0, c)
            # 1 == night
            type2, dv2, fwd2 = card_action(1, c)
            if 1 == type1:
                r_sum += dv1
                total_food += dv1
            elif 2 == type1:
                r_sum += dv1
                total_gold += dv1
            elif 3 == type1:
                r_sum += dv1
            else:
                if 0 == fwd1:
                    dv1 = (-1) * dv1
                outer, inner = go_dest_id(player_data[turn_id].b_id, dv1)
                res1, food1, gold1 = resource_dest(outer, r_sum, total_food, total_gold)
                res2, food2, gold2 = resource_dest(inner, r_sum, total_food, total_gold)
                if (food1 < 0 or gold1 < 0) and (food2 < 0 or gold2 < 0):
                    # fail
                    continue
                elif food2 < 0 or gold2 < 0:
                    r_sum, total_food, total_gold = res1, food1, gold1
                    dest = outer
                    dir1 = 1
                elif food1 < 0 or gold1 < 0:
                    r_sum, total_food, total_gold = res2, food2, gold2
                    dest = inner
                    dir1 = 2
                else:
                    if res2 > res1:
                        r_sum, total_food, total_gold = res2, food2, gold2
                        dest = inner
                        dir1 = 2
                    else:
                        r_sum, total_food, total_gold = res1, food1, gold1
                        dest = outer
                        dir1 = 1
            
            if 1 == type2:
                r_sum += dv2
                total_food += dv2
            elif 2 == type2:
                r_sum += dv2
                total_gold += dv2
            elif 3 == type2:
                r_sum += dv2
            else:
                if 0 == fwd2:
                    dv2 = (-1) * dv2
                outer, inner = go_dest_id(dest, dv2)
                res1, food1, gold1 = resource_dest(outer, r_sum, total_food, total_gold)
                res2, food2, gold2 = resource_dest(inner, r_sum, total_food, total_gold)
                if (food1 < 0 or gold1 < 0) and (food2 < 0 or gold2 < 0):
                    # fail
                    continue
                elif food2 < 0 or gold2 < 0:
                    r_sum, total_food, total_gold = res1, food1, gold1
                    dir2 = 1
                    #dest = outer
                elif food1 < 0 or gold1 < 0:
                    r_sum, total_food, total_gold = res2, food2, gold2
                    dir2 = 2
                    #dest = inner
                else:
                    if res2 > res1:
                        r_sum, total_food, total_gold = res2, food2, gold2
                        dir2 = 2
                        #dest = inner
                    else:
                        r_sum, total_food, total_gold = res1, food1, gold1
                        dir2 = 1
                        #dest = outer    
            
            if r_sum > resource_max:
                resource_max = r_sum
                s_card = c
                sdir1 = dir1
                sdir2 = dir2
        r_sum = 0
    return s_card, sdir1, sdir2, resource_max
    
def forward_ai():
    dir1 = 2
    dir2 = 2
    sdir1 = 1
    sdir2 = 1
    step_max = 0
    total_food = 0
    total_gold = 0
    r_sum = 0
    s_card = -1
    first = 1
    org_food = 0
    org_gold = 0
    type1, dv1, fwd1 = 0, 0, 0
    type2, dv2, fwd2 = 0, 0, 0
    for i in range(0, dock_num):
        if 1 == player_data[turn_id].dtype[i]:
            org_food += player_data[turn_id].dvalue[i]
        elif 2 == player_data[turn_id].dtype[i]:
            org_gold += player_data[turn_id].dvalue[i]
    
    for c in range(0, total_card_num):
        if 2 == player_data[turn_id].marked_card[c]:
            if 1 == first:
                s_card = c
                first = 0
                
            total_food = org_food
            total_gold = org_gold
            dest = player_data[turn_id].b_id
            
            # 0 == night
            type1, dv1, fwd1 = card_action(0, c)
            # 1 == night
            type2, dv2, fwd2 = card_action(1, c)
            if 1 == type1:
                r_sum += dv1
                total_food += dv1
                dv1 = 0
            elif 2 == type1:
                r_sum += dv1
                total_gold += dv1
                dv1 = 0
            elif 3 == type1:
                #r_sum += dv1
                dv1 = 0
            else:
                if 0 == fwd1:
                    dv1 = (-1) * dv1
                outer, inner = go_dest_id(dest, dv1)
                res1, food1, gold1 = resource_dest(outer, r_sum, total_food, total_gold)
                res2, food2, gold2 = resource_dest(inner, r_sum, total_food, total_gold)
                if (food1 < 0 or gold1 < 0) and (food2 < 0 or gold2 < 0):
                    # fail
                    continue
                elif food2 < 0 or gold2 < 0:
                    dest = outer
                    dir1 = 1
                elif food1 < 0 or gold1 < 0:
                    dest = inner
                    dir1 = 2
                else:
                    dest = inner
                    dir1 = 2
            
            if 1 == type2:
                r_sum += dv2
                total_food += dv2
                dv2 = 0
            elif 2 == type2:
                r_sum += dv2
                total_gold += dv2
                dv2 = 0
            elif 3 == type2:
            #    r_sum += dv2
                dv2 = 0
            else:
                if 0 == fwd2:
                    dv2 = (-1) * dv2
                outer, inner = go_dest_id(dest, dv2)
                res1, food1, gold1 = resource_dest(outer, r_sum, total_food, total_gold)
                res2, food2, gold2 = resource_dest(inner, r_sum, total_food, total_gold)
                if (food1 < 0 or gold1 < 0) and (food2 < 0 or gold2 < 0):
                    # fail
                    continue
                elif food2 < 0 or gold2 < 0:
                    dir2 = 1
                elif food1 < 0 or gold1 < 0:
                    dir2 = 2
                else:
                    dir2 = 2
            
            if dv1 + dv2 > step_max:
                step_max = dv1 + dv2
                s_card = c
                sdir1 = dir1
                sdir2 = dir2
        r_sum = 0
    return s_card, sdir1, sdir2, step_max
    
def ai(t_id):
    global  player_data, dice_value1, dice_value2
    s_card = 0
    dir1 = 1
    dir2 = 1
    if start_p == t_id and 0 == player_data[t_id].mode:
        dice_value1 = random.randint(0, 23)
        dice_value2 = random.randint(0, 23)
        draw_inner_item(screen)
        pygame.display.update()
        time.sleep(1)
        r = random.randint(0, 2)
        if 0 == r:
            card1, d1, d2, max1 = forward_ai()
            dice_value1, dice_value2 = dice_value2, dice_value1
            card2, sd1, sd2, max2 = forward_ai()
            if max1 > max2: # back to original
                s_card = card1
                dir1 = d1
                dir2 = d2
                dice_value1, dice_value2 = dice_value2, dice_value1
            else: # swap dice
                s_card = card2
                dir1 = sd1
                dir2 = sd2
        else: # 1, 2 == r
            card1, d1, d2, max1 = resource_ai()
            dice_value1, dice_value2 = dice_value2, dice_value1
            card2, sd1, sd2, max2 = resource_ai()
            if max1 > max2: # back to original
                s_card = card1
                dir1 = d1
                dir2 = d2
                dice_value1, dice_value2 = dice_value2, dice_value1
            else: # swap dice
                s_card = card2
                dir1 = sd1
                dir2 = sd2
        player_data[t_id].selected_card_value = s_card
        player_data[t_id].marked_card[s_card] = 1
        player_data[t_id].mode = 6
        draw_inner_item(screen)
        pygame.display.update()
    elif 0 == player_data[t_id].mode:
        r = random.randint(0, 2)
        if 0 == r:
            s_card, dir1, dir2, max1 = forward_ai()
        else: # 1, 2 == r
            s_card, dir1, dir2, max1 = resource_ai()
        player_data[t_id].selected_card_value = s_card
        player_data[t_id].marked_card[s_card] = 1
        player_data[t_id].mode = 6
    
    return dir1, dir2

def take_treasure(put_id, take_id):
    global player_data
    
    ts_num = num_of_treasure_own(take_id)
    if ts_num <= 0:
        return
    r = random.randint(1, ts_num)
    
    for i in range (2, treasure_num):
        if 0 == player_data[take_id].treasure[i]:
            continue
        else:
            r -= 1
            
        if 0 == r:
            player_data[take_id].treasure[i] = 0
            player_data[put_id].treasure[i] = 1
            break
    
# make sure fight_text is NOT "None", "Null" or "Draw" before take    
def take_ai(put_id, take_id):
    global player_data
    
    take_num = 0
    
    # dvalue, index is 0 based
    dvalue = [0] * dock_num
    for i in range(0, dock_num):
        dvalue[i] = (i, player_data[take_id].dvalue[i])
    
    # big to little    
    sorted_value = sorted(dvalue, key=lambda l:l[1], reverse=True)
    
    if [0, 0, 0, 0, 0] == player_data[take_id].dvalue[:]:
        take_treasure(put_id, take_id)
    # Check my treasure card, so it's not cheat
    elif [1, 1, 1, 1] != player_data[put_id].treasure[6:]:
        if num_of_treasure_own(take_id) > 0:
            take_treasure(put_id, take_id)
        else:
            take_dock_item(put_id, take_id, sorted_value[0][0])
    else:
        take_dock_item(put_id, take_id, sorted_value[0][0])
            
def take_dock_item(put_id, take_id, sv):
    type = player_data[take_id].dtype[sv]
    
    take_num = take_item(take_id, sv)
    get_dock_resource(type, take_num, put_id)
            
            
def total_dock_item(f_id, type):
    total = 0
    
    for i in range(0, dock_num):
        if type == player_data[f_id].dtype[i]:
            total += player_data[f_id].dvalue[i]   
    return total
    
def fight_ai(f_id):
    global player_data, fight_group
    
    cannon_total = 0
    max_cannon_and_dice = 0
    att = fight_group[0]
    
    # calc total cannon
    cannon_total = total_dock_item(f_id, 3)
    
    # attacker
    if f_id == att:
        for f in fight_group[1:]:
            cannon_num = total_dock_item(f, 3)
            if  cannon_num > max_cannon_and_dice:
                max_cannon_and_dice = cannon_num
        
        # maximum fight dice is 10
        max_cannon_and_dice += 10
    else:
        # defender       
        if "win" == player_data[att].fight_solution:
            return
        
        max_cannon_and_dice = player_data[att].fight_cannon
        max_cannon_and_dice += player_data[att].fight_dice
        
    if cannon_total <= max_cannon_and_dice:
        spend_dock_resource(3, cannon_total, f_id)
        player_data[f_id].fight_cannon = cannon_total
    else:
        spend_dock_resource(3, max_cannon_and_dice+1, f_id)
        player_data[f_id].fight_cannon = max_cannon_and_dice+1
        
    # Roll fight dice
    roll_fight_dice(f_id, att)

def roll_fight_dice(f_id, att):
    global player_data, fight_group
    
    if "win" == player_data[att].fight_solution:
        return
    
    # Roll fight dice
    r = random.randint(0, 11)
    player_data[f_id].fight_dice = r
    
    if 11 == r:
        player_data[f_id].fight_score = "max"
        player_data[f_id].fight_solution = "win"
    elif f_id != att:
        # r < 11
        player_data[f_id].fight_score = player_data[f_id].fight_dice + player_data[f_id].fight_cannon
        # if attacker roll 11, defender will return early
        if player_data[f_id].fight_score > player_data[att].fight_score:
            player_data[f_id].fight_solution = "win"
        elif player_data[f_id].fight_score == player_data[att].fight_score:
            player_data[f_id].fight_solution = "draw"
    else:
        # f_id == attacker and r < 11
        player_data[f_id].fight_score = player_data[f_id].fight_dice + player_data[f_id].fight_cannon
    
    # f_id is last and attacker is NOT win   
    if f_id == fight_group[-1]:
        last_fight_done()
    
def last_fight_done():
    global player_data

    attack_win = 0
    attack_draw = 0
    
    for f in fight_group[1:]:
        if "draw" == player_data[f].fight_solution:
            attack_draw += 1
        # "" means defeated
        elif "" == player_data[f].fight_solution:
            attack_win += 1
    
    l_f = len(fight_group)
    l_f -= 1
    
    if l_f == attack_draw:
        player_data[fight_group[0]].fight_solution = "draw"
    elif l_f == attack_win:
        player_data[fight_group[0]].fight_solution = "win"
    
        
def remain_treasure_card():
    global treasure_card
    sum = 0
    for i in range(0, treasure_num):
        if 0 == treasure_card[i]:
            sum += 1
    return sum
    
def get_treasure(t_id, b_id):
    global player_data, treasure_card, main_map
    index = 0
    remain_tc = remain_treasure_card()
    if remain_tc > 0:
        tc = random.randint(1, remain_tc)
        while tc > 0:
            if 0 == treasure_card[index]:
                tc -= 1
            if tc > 0:
                index += 1
        
        treasure_card[index] = 1
        player_data[t_id].treasure[index] = 1
        
        if 0 == index: #food
            #type 1, food
            get_dock_resource(1, 7, turn_id)
        elif 1 == index: #gold
            #type 2, gold
            get_dock_resource(2, 7, turn_id)
    main_map[b_id].type = 0

# return 0: NOT fight, 1: fight
def do_fight(t_id, b_id):
    global player_num, player_data, fight_group, fight_id
    
    near = []
    
    if 0 == b_id:
        return 0
    
    dof = 0
    
    for i in range(1, player_num):
        f = (t_id + i)%player_num
        
        if b_id == player_data[f].b_id:
            player_data[f].mode = 7
            near.append(f)
            dof = 1
    
    if 1 == dof:
        player_data[t_id].mode = 7
        fight_group.append(t_id)
        fight_group.extend(near)
        #assign fight_id
        fight_id = t_id
        cannon_fire.play()
    
    return dof
    
def step_done(t_id, b_id):
    global player_data, main_map, draw_player_thread, turn_id
    #type:0 = nothing,1 = treasure, 2 = gold coin, 3 = food
    type  = main_map[b_id].type
    value = main_map[b_id].value
    fail = 0       
    
    if 1 == type:
        get_treasure(t_id, b_id)
    elif 2 == type:
        #spend gold
        fail = spend_dock_resource(2, value, turn_id)
    elif 3 == type:
        #spend food
        fail = spend_dock_resource(1, value, turn_id)
    #else: # 0 == type
    
    if 1 == fail:
        player_data[t_id].mode = 1
        player_data[t_id].step = 1
        player_data[t_id].forward = 0
        player_data[t_id].dir[draw_player_thread.is_night] = 1
    else:
        player_data[t_id].mode = 6
        player_data[t_id].forward = 1
        next_turn()
    
def end_turn():
    global player_data, start_p, turn_id, draw_player_thread
    
    for i in range(0, player_num):
        player_data[i].mode = 0
        player_data[i].handle_done = [0, 0]
        player_data[i].selected_card_value = None
        player_data[i].show_card = 2
        pick_up_one_card(i)
    
    draw_player_thread.is_night = 0
    start_p = (start_p+1)%player_num
    turn_id = start_p

def handle_card(mouse_loc):
    global player_data, turn_id
    (mouseX, mouseY) = mouse_loc
    card_x =  margin+big_block+inner_gap
    card_y =  margin+big_block+inner_gap+di_1_2.get_height()+button1.get_height()+inner_gap
    for i in range(0, total_card_num):
        if 2 == player_data[turn_id].marked_card[i]:        
            if card_x <= mouseX <= card_x + mv2.get_width() and card_y <= mouseY <= card_y + mv2.get_height():
                if None == player_data[turn_id].selected_card_value:
                    player_data[turn_id].selected_card_value = i
                    player_data[turn_id].marked_card[i] = 1
                else:
                    player_data[turn_id].marked_card[player_data[turn_id].selected_card_value] = 2
                    player_data[turn_id].selected_card_value = i
                    player_data[turn_id].marked_card[i] = 1
            card_y += mv2.get_height() + inner_gap
    if None != player_data[turn_id].selected_card_value and card_x <= mouseX <= card_x + button1.get_width() and card_y <= mouseY <= card_y + button1.get_height():
        player_data[turn_id].mode = 6
        player_data[turn_id].show_card = 0
        next_turn()

def next_fight():
    global fight_id, fight_group, player_data, cannon_sel, take_sel, cannon_not_enough
    
    draw_all()
    time.sleep(2)
    
    cannon_not_enough = 1
    click_take_item = 0
    cannon_sel = None
    take_sel = None
    
    if 7 == player_data[fight_id].mode:
        player_data[fight_id].mode = 8
    elif 8 == player_data[fight_id].mode:
        player_data[fight_id].mode = 9
        # if last
        if fight_id == fight_group[-1]:
            att = fight_group[0]
            player_data[att].mode = 9
    
    # if last
    if fight_id == fight_group[-1] and 8 == player_data[fight_id].mode:
        fight_id = fight_group[1]
        return
    
    fg_index = fight_group.index(fight_id)
    fight_id = fight_group[(fg_index+1)%len(fight_group)]
    
        
#1 for all player mode are 6, 0 for NOT
def all_player_mode6():
    for i in range(0, player_num):
        if 6 != player_data[i].mode:
            return 0
    return 1
        
def main():
    global draw_player_thread, player_data, dice_value1, dice_value2, turn_id, start_p, player_num, fight_group, fight_id, cannon_not_enough, cannon_sel, take_sel, click_take_item
    
    dir1 = 1
    dir2 = 1
    
    generate_map()
    generate_dock()
    generate_player_card()
    draw_player_thread.start()
    
    # test
    #player_data[0].IsAI = 1
    
    ## test goal game
    #player_data[0].goal_game = 1
    #start_p = 0
    #turn_id = 5
    #
    #for i in range(0, player_num):
    #    player_data[i].dir[0],  player_data[i].dir[1] = ai(i)
    ## end test goal game
    
    ## test fight case
    #player_data[1].treasure = [0, 0, 1, 0, 1, 0, 1, 0, 1, 1]
    #treasure_card = [0, 0, 1, 0, 1, 0, 1, 0, 1, 1]
    #turn_id = 1
    #start_p = 1
    #
    #for i in range(0, player_num):
    #    player_data[i].dir[0],  player_data[i].dir[1] = ai(i)
    #
    #    player_data[i].mode = 7
    #    player_data[i].b_id = 1
    #    player_data[i].next_id = 1
    #    # b_id = 1
    #    player_data[i].x = player_data[i].loc[1][0]
    #    player_data[i].y = player_data[i].loc[1][1]
    #
    #fight_id = 1    
    #fight_group = [1, 2, 3, 4, 5, 0]
    #player_data[1].dtype[2]  = 3
    #player_data[1].dvalue[2] = 6
    #player_data[0].dtype[2]  = 3
    #player_data[0].dvalue[2] = 6
    ## end test fight case
    # end test
    while True:
        draw_all()
        
        if 0 == player_data[turn_id].IsAI:
            if start_p == turn_id and 0 == player_data[turn_id].mode:
                player_data[turn_id].mode = 3
            elif 0 == player_data[turn_id].mode:
                player_data[turn_id].mode = 5
                
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if None != fight_id:
                click_take_item = 0
                if 0 == player_data[fight_id].IsAI and 7 == player_data[fight_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    if "win" != player_data[fight_group[0]].fight_solution:
                        (f_x, f_y) = fight_btn_loc
                        (c_x, c_y) = cannon_btn_loc
                        (mouseX, mouseY) = pygame.mouse.get_pos()
                        if f_x <= mouseX <= f_x+button1.get_width() and f_y <= mouseY <= f_y+button1.get_height():
                            roll_fight_dice(fight_id, fight_group[0])
                            next_fight()
                            break
                        if c_x <= mouseX <= c_x+button1.get_width() and c_y <= mouseY <= c_y+button1.get_height():
                            use_cannon()
                        if None != cannon_sel:
                            # Take one cannon
                            cn = take_item(fight_id, cannon_sel, 1)
                            if None != cn:
                                player_data[fight_id].fight_cannon += cn
                    elif 11 == player_data[fight_group[0]].fight_dice:
                        (f_x, f_y) = fight_btn_loc
                        (mouseX, mouseY) = pygame.mouse.get_pos()
                        if f_x <= mouseX <= f_x+button1.get_width() and f_y <= mouseY <= f_y+button1.get_height():
                            next_fight()
                            break
                elif 8 == player_data[fight_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    (mouseX, mouseY) = pygame.mouse.get_pos()
                    put_id, take_id, status = fight_sol()
                    if 0 == status and 0 == player_data[put_id].IsAI:
                        (f_x, f_y) = fight_btn_loc
                        if f_x <= mouseX <= f_x+button1.get_width() and f_y <= mouseY <= f_y+button1.get_height():
                            take_ai(put_id, take_id)
                            next_fight()
                            break
                        
                    if None != take_sel:
                        click_take_item = 1
                    handle_fight_solution(0)
                    break
                    
            elif 0 == player_data[turn_id].IsAI:
                if 3 == player_data[turn_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    (mouseX, mouseY) = pygame.mouse.get_pos()
                    (x, y) = (margin+big_block+inner_gap, margin+big_block+inner_gap+di_1_2.get_height())
                    if x <= mouseX <= x+button1.get_width() and y <= mouseY <= y+button1.get_height():
                        dice1 = random.randint(0, 23)
                        dice2 = random.randint(0, 23)
                        dice_value1 = dice1
                        dice_value2 = dice2
                        player_data[turn_id].mode = 4
                        break
                if 4 == player_data[turn_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    (mouseX, mouseY) = pygame.mouse.get_pos()
                    (x, y) = (margin+big_block+inner_gap, margin+big_block+inner_gap+di_1_2.get_height())
                    if x <= mouseX <= x+button1.get_width() and y <= mouseY <= y+button1.get_height():
                        (dice_value1, dice_value2) = (dice_value2, dice_value1)
                    handle_card((mouseX, mouseY))
                    break
                if 5 == player_data[turn_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    (mouseX, mouseY) = pygame.mouse.get_pos()
                    handle_card((mouseX, mouseY))
                    break
                if 2 == player_data[turn_id].mode and event.type == pygame.MOUSEBUTTONDOWN:
                    (mouseX, mouseY) = pygame.mouse.get_pos()
                    aimg, aimg_alpha, loc1, loc2 = bid_to_arrow_image_and_pos(player_data[turn_id].b_id)
                    (x1, y1) = loc1
                    (x2, y2) = loc2
                    if 1 == player_data[turn_id].forward:
                        outer, inner = go_dest_id(player_data[turn_id].b_id, 1)
                    else:
                        outer, inner = go_dest_id(player_data[turn_id].b_id, -1)
                                    
                    if x1 < mouseX < x1 + aimg.get_width() and y1 < mouseY < y1 + aimg.get_height():
                        player_data[turn_id].next_id = outer
                        player_data[turn_id].dir[draw_player_thread.is_night] = 1
                        player_data[turn_id].mode = 1
                        break
                    elif x2 < mouseX < x2 + aimg.get_width() and y2 < mouseY < y2 + aimg.get_height():
                        player_data[turn_id].next_id = inner
                        player_data[turn_id].dir[draw_player_thread.is_night] = 2
                        player_data[turn_id].mode = 1
                        break
                
        if 1 == player_data[turn_id].IsAI and 0 == player_data[turn_id].mode:
            player_data[turn_id].dir[0],  player_data[turn_id].dir[1] =  ai(turn_id)
            # display back card
            player_data[turn_id].show_card = 0
            next_turn()
        
        if 1 == all_player_mode6() and 6 == player_data[turn_id].mode:
            if 0 == player_data[turn_id].handle_done[draw_player_thread.is_night]:
                player_data[turn_id].show_card = 1
                player_data[turn_id].handle_done[draw_player_thread.is_night] = 1
                draw_selected_card(turn_id, start_p, player_data[turn_id].mode)
                pygame.display.update()
                
                handle_step(draw_player_thread.is_night, player_data[turn_id].dir[draw_player_thread.is_night])
                
            elif 1 == player_data[turn_id].handle_done[draw_player_thread.is_night] and 0 == player_data[turn_id].step:
                next_turn()
            
            if player_data[turn_id].step > 0:
                player_data[turn_id].mode = 1       
        elif 1 == player_data[turn_id].mode and 0 == player_data[turn_id].step:
            # if NOT fight
            if 0 == do_fight(turn_id, player_data[turn_id].b_id):
                # do spend_dock_resource or get_treasure 
                step_done(turn_id, player_data[turn_id].b_id)
        elif None != fight_id:
            if 7 == player_data[fight_id].mode and 1 == player_data[fight_id].IsAI:
                fight_ai(fight_id)
                next_fight()
            # for AI and human, but human only for "None" and "Draw"
            elif 8 == player_data[fight_id].mode:
                handle_fight_solution(0)
            elif 9 == player_data[fight_id].mode:
                end_fight()
            
    pygame.quit()
    quit()

if __name__ == "__main__":
    main()