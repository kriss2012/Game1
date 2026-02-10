"""
Create placeholder images for Mahabharata Quest
Generates all required image files with Indian mythology theme colors and patterns
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create Image folder if it doesn't exist
image_folder = 'Image'
if not os.path.exists(image_folder):
    os.makedirs(image_folder)
    print(f"Created {image_folder} folder")

def create_solid_image(filename, width, height, color, text=""):
    """Create a solid color image"""
    img = Image.new('RGB', (width, height), color)
    draw = ImageDraw.Draw(img)
    
    if text:
        try:
            # Try to use a font, fallback to default
            draw.text((width//4, height//4), text, fill=(255,255,255))
        except:
            pass
    
    img.save(os.path.join(image_folder, filename))
    print(f"✓ Created: {filename}")

def create_textured_image(filename, width, height, base_color, accent_color, text=""):
    """Create a simple textured image"""
    img = Image.new('RGB', (width, height), base_color)
    draw = ImageDraw.Draw(img)
    
    # Add some pattern
    for i in range(0, width, 10):
        draw.line([(i, 0), (i, height)], fill=accent_color, width=1)
    for i in range(0, height, 10):
        draw.line([(0, i), (width, i)], fill=accent_color, width=1)
    
    # Add text if provided
    if text:
        try:
            draw.text((width//3, height//3), text, fill=(255,255,255))
        except:
            pass
    
    img.save(os.path.join(image_folder, filename))
    print(f"✓ Created: {filename}")

# Colors inspired by Indian mythology
GOLD = (218, 165, 32)
SAFFRON = (255, 140, 0)
SACRED_BLUE = (25, 25, 112)
JEWEL_RED = (139, 0, 0)
EMERALD = (0, 100, 0)
TEMPLE_WHITE = (230, 230, 230)
DARK_STONE = (64, 64, 64)

print("\n🎨 Creating Indian Mythology Themed Images...\n")

# ========== CRITICAL IMAGES ==========
print("Creating CRITICAL images:")

# 1. Background Map
create_textured_image('ancient_india_map_1600x900.jpg', 1600, 900, (139, 101, 76), GOLD, "Ancient India")

# 2. Sacred Stones (Pathway tiles)
create_textured_image('sacred_stone_40x27.jpg', 40, 27, DARK_STONE, GOLD, "")
create_textured_image('sacred_stone_27x40.jpg', 27, 40, DARK_STONE, GOLD, "")
create_textured_image('sacred_stone_selected_40x27.jpg', 40, 27, GOLD, (255, 255, 255), "")
create_textured_image('sacred_stone_selected_27x40.jpg', 27, 40, GOLD, (255, 255, 255), "")

# ========== RESOURCES ==========
print("\nCreating RESOURCE images:")

# Prasad icons
create_solid_image('prasad_25x25.jpg', 25, 25, GOLD)
create_solid_image('prasad_50x50.jpg', 50, 50, GOLD)

# Gem icons
create_solid_image('gem_25x25.jpg', 25, 25, JEWEL_RED)
create_solid_image('gem_50x50.jpg', 50, 50, JEWEL_RED)
create_solid_image('gem_14x14.gif', 14, 14, JEWEL_RED)

# Divine Weapon icons
create_solid_image('divine_weapon_25x25.gif', 25, 25, SACRED_BLUE)
create_solid_image('divine_weapon_50x50.gif', 50, 50, SACRED_BLUE)

# ========== TREASURES ==========
print("\nCreating TREASURE images:")

create_solid_image('divine_artifact_30x30.gif', 30, 30, SAFFRON)
create_solid_image('divine_artifact_25x25.gif', 25, 25, SAFFRON)
create_solid_image('divine_artifact_50x50.gif', 50, 50, SAFFRON)

# ========== GAME ICONS ==========
print("\nCreating GAME ICON images:")

create_solid_image('sacred_start_50x50.gif', 50, 50, TEMPLE_WHITE)
create_solid_image('turn0_50x50.gif', 50, 50, SACRED_BLUE)
create_solid_image('turn1_50x50.gif', 50, 50, JEWEL_RED)
create_solid_image('turn2_50x50.gif', 50, 50, EMERALD)
create_solid_image('turn3_50x50.gif', 50, 50, SAFFRON)
create_solid_image('turn4_50x50.gif', 50, 50, GOLD)
create_solid_image('turn5_50x50.gif', 50, 50, SACRED_BLUE)
create_solid_image('destiny_dice_50x48.gif', 50, 48, (128, 0, 128))
create_solid_image('victory_50x48.gif', 50, 48, GOLD)

# ========== CARD IMAGES ==========
print("\nCreating CARD images:")

card_images = [
    'move_move_100x50.jpg',
    'move_weapon_100x50.jpg',
    'weapon_move_100x50.jpg',
    'prasad_gem_100x50.jpg',
    'gem_prasad_100x50.jpg',
    'weapon_weapon_100x50.jpg',
    '-1_prasad_100x50.jpg',
    '-2_gem_100x50.jpg',
    'prasad_-2_100x50.jpg',
    'gem_-1_100x50.jpg',
    'back_move_100x50.jpg',
    'move_back_100x50.jpg',
]

for card in card_images:
    # Alternate between colors for visual distinction
    if 'weapon' in card:
        color = SACRED_BLUE
    elif 'gem' in card:
        color = JEWEL_RED
    elif 'prasad' in card:
        color = GOLD
    else:
        color = SAFFRON
    
    create_textured_image(card, 100, 50, color, (255, 255, 255))

# ========== CARD BACK DESIGNS ==========
print("\nCreating CARD BACK designs:")

back_colors = [SACRED_BLUE, JEWEL_RED, EMERALD, SAFFRON, GOLD, (128, 0, 128)]
for i in range(6):
    create_textured_image(f'back{i}.png', 100, 50, back_colors[i], (255, 255, 255), f"Back{i}")
    create_textured_image(f'back_card{i}.png', 100, 50, back_colors[i], (255, 255, 255), f"Card{i}")

# ========== BUTTON & DICE IMAGES ==========
print("\nCreating BUTTON & DICE images:")

create_solid_image('button1_100x50.gif', 100, 50, GOLD)
create_solid_image('button2_100x50.gif', 100, 50, JEWEL_RED)

# Dice images (there are many variants in the original)
dice_combinations = [
    ('die-1+2.gif', SACRED_BLUE),
    ('die-1+3.gif', JEWEL_RED),
    ('die-1+4.gif', EMERALD),
    ('die-1+5.gif', SAFFRON),
    ('die-2+1.gif', GOLD),
    ('die-2+3.gif', (128, 0, 128)),
    ('die-2+4.gif', SACRED_BLUE),
    ('die-2+6.gif', JEWEL_RED),
    ('die-3+1.gif', EMERALD),
    ('die-3+2.gif', SAFFRON),
    ('die-3+5.gif', GOLD),
    ('die-3+6.gif', (128, 0, 128)),
    ('die-4+1.gif', SACRED_BLUE),
    ('die-4+2.gif', JEWEL_RED),
    ('die-4+5.gif', EMERALD),
    ('die-4+6.gif', SAFFRON),
    ('die-5+1.gif', GOLD),
    ('die-5+3.gif', (128, 0, 128)),
    ('die-5+4.gif', SACRED_BLUE),
    ('die-5+6.gif', JEWEL_RED),
    ('die-6+2.gif', EMERALD),
    ('die-6+3.gif', SAFFRON),
    ('die-6+4.gif', GOLD),
    ('die-6+5.gif', (128, 0, 128)),
]

for dice_name, color in dice_combinations:
    create_solid_image(dice_name, 32, 32, color)

# ========== PLAYER PAWNS (if needed) ==========
print("\nCreating PLAYER PAWN images:")

pawn_colors = [SACRED_BLUE, JEWEL_RED, EMERALD, SAFFRON, GOLD, (128, 0, 128)]
for i, color in enumerate(pawn_colors):
    pawn_num = [2, 3, 4, 5, 6, 8][i]  # Original pawn numbers
    create_solid_image(f'pawn{pawn_num}.gif', 24, 24, color)

# ========== OLD REFERENCE IMAGES (keep for compatibility) ==========
print("\nCreating BACKUP/REFERENCE images (old names):")

# Keep some old names for any remaining references
create_solid_image('gold_coin_14x14.gif', 14, 14, GOLD)
create_solid_image('food_25x25.jpg', 25, 25, SAFFRON)
create_solid_image('gold_25x25.jpg', 25, 25, GOLD)
create_solid_image('cannon_25x25.gif', 25, 25, SACRED_BLUE)
create_solid_image('treasure_30x30.gif', 30, 30, JEWEL_RED)
create_solid_image('treasure_25x25.gif', 25, 25, JEWEL_RED)
create_solid_image('treasure_50x50.gif', 50, 50, JEWEL_RED)

# Additional images that might be referenced
create_solid_image('cannon_50x50.gif', 50, 50, SACRED_BLUE)
create_solid_image('food_50x50.jpg', 50, 50, SAFFRON)
create_solid_image('gold_50x50.jpg', 50, 50, GOLD)
create_solid_image('arrow_30x30.gif', 30, 30, EMERALD)
create_solid_image('cannon_sea_50x50.jpg', 50, 50, SACRED_BLUE)
create_solid_image('clockwise_50x50.jpg', 50, 50, GOLD)
create_solid_image('counter_clockw_50x50.jpg', 50, 50, GOLD)
create_solid_image('Pentagon_50x48.gif', 50, 48, SACRED_BLUE)
create_solid_image('win_50x48.gif', 50, 48, GOLD)

print("\n" + "="*50)
print("✅ All placeholder images created successfully!")
print("="*50)
print(f"\n📁 Total images created: {len(os.listdir(image_folder))}")
print(f"📍 Location: {os.path.abspath(image_folder)}")
print("\n🎮 You can now run: python koxinga.py")
print("\n💡 TIP: Replace these placeholder images with proper Indian mythology themed graphics")
print("   See IMAGE_CREATION_GUIDE.md for detailed specifications")
