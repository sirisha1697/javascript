import random

# Dice faces using emojis 🎲
dice_faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}

print("🎲 Welcome to Dice Roller Simulator 🎲\n")

while True:
    roll = input("👉 Press Enter to roll the dice (or type 'q' to quit): ")
    
    if roll.lower() == 'q':
        
        print("👋 Exiting Dice Roller. Bye!")
        break

    result = random.randint(1, 6)
    print(f"\n🎯 You rolled: {result} {dice_faces[result]}\n")
