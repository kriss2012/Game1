"""
Verify that Mahabharata Quest is ready to play
"""

import os
import sys

print("\n" + "="*60)
print("🏛️  MAHABHARATA QUEST - Setup Verification")
print("="*60)

all_good = True

# Check Python version
print(f"\n✓ Python version: {sys.version.split()[0]}")

# Check Pygame
try:
    import pygame
    print(f"✓ Pygame installed: {pygame.__version__}")
except ImportError:
    print("✗ Pygame NOT found - Install with: pip install pygame")
    all_good = False

# Check core game files
print("\n📁 Checking Game Files:")
required_files = [
    'koxinga.py',
    'game_map.py',
    'game_player.py',
    'mythread.py',
    'wqy-zenhei.ttf'
]

for file in required_files:
    if os.path.exists(file):
        print(f"  ✓ {file}")
    else:
        print(f"  ✗ {file} MISSING")
        all_good = False

# Check Image folder
print("\n🎨 Checking Images:")
if os.path.exists('Image'):
    image_count = len(os.listdir('Image'))
    print(f"  ✓ Image folder exists")
    print(f"  ✓ Total images: {image_count}")
    
    critical_images = [
        'ancient_india_map_1600x900.jpg',
        'sacred_stone_40x27.jpg',
        'prasad_25x25.jpg',
        'gem_25x25.jpg',
        'divine_weapon_25x25.gif'
    ]
    
    missing = []
    for img in critical_images:
        if not os.path.exists(f'Image/{img}'):
            missing.append(img)
    
    if missing:
        print(f"  ⚠️  Missing critical images: {len(missing)}")
        for m in missing:
            print(f"     - {m}")
        all_good = False
    else:
        print(f"  ✓ All critical images present")
else:
    print("  ✗ Image folder NOT found")
    all_good = False

# Check Sound folder
print("\n🔊 Checking Audio:")
if os.path.exists('Sound'):
    sound_count = len(os.listdir('Sound'))
    print(f"  ✓ Sound folder exists")
    print(f"  ✓ Total audio files: {sound_count}")
    
    if os.path.exists('Sound/Cannon_Fire.wav'):
        print(f"  ✓ Cannon_Fire.wav found")
    else:
        print(f"  ✗ Cannon_Fire.wav MISSING")
        all_good = False
else:
    print("  ✗ Sound folder NOT found")
    all_good = False

# Check Documentation
print("\n📚 Checking Documentation:")
docs = [
    'CONVERSION_GUIDE.md',
    'MYTHOLOGICAL_REFERENCE.md',
    'IMAGE_CREATION_GUIDE.md',
    'CONVERSION_STATUS.md'
]

for doc in docs:
    if os.path.exists(doc):
        print(f"  ✓ {doc}")
    else:
        print(f"  ⚠️  {doc} not found")

# Final status
print("\n" + "="*60)
if all_good:
    print("✅ READY TO PLAY!")
    print("="*60)
    print("\n🎮 Start the game with:")
    print("   python koxinga.py")
    print("\n📖 For guides and information:")
    print("   - Read CONVERSION_GUIDE.md")
    print("   - Read MYTHOLOGICAL_REFERENCE.md")
    print("   - Read CONVERSION_STATUS.md")
else:
    print("⚠️  SETUP INCOMPLETE - See errors above")
    print("="*60)

print("\n")
