import random

# Function to simulate rolling a dice 'n' times
def roll_dice(n_rolls, sides=6):
    results = []
    for _ in range(n_rolls):
        roll = random.randint(1, sides)  # Random integer from 1 to 'sides'
        results.append(roll)
    return results

# Number of rolls
n_rolls = 20

# Simulate rolling a 6-sided dice 20 times
dice_results = roll_dice(n_rolls)

# Count how many times we get a 6
num_sixes = dice_results.count(6)

print(f"Dice rolls: {dice_results}")
print(f"Number of 6's: {num_sixes}")


# Simulate 100 rolls
dice_100 = roll_dice(100)
num_sixes_100 = dice_100.count(6)

print(f"In 100 rolls, number of 6's: {num_sixes_100}")


dice_8 = roll_dice(100, sides=8)
num_eights = dice_8.count(8)
print(f"8-sided dice: number of 8's in 100 rolls: {num_eights}")

# Example: 12-sided dice
dice_12 = roll_dice(100, sides=12)
num_twelves = dice_12.count(12)
print(f"12-sided dice: number of 12's in 100 rolls: {num_twelves}")