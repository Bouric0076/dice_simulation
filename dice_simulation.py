import random

def roll_dice():
    """
    Simulate a dice roll using a random number between 0 and 1.
    The range [0, 1) is divided into 6 equal parts, each = 1/6.
    
    Face mapping:
        0       <= r < 1/6  -> Face 1
        1/6     <= r < 2/6  -> Face 2
        2/6     <= r < 3/6  -> Face 3
        3/6     <= r < 4/6  -> Face 4
        4/6     <= r < 5/6  -> Face 5
        5/6     <= r < 1    -> Face 6
    """
    r = random.random()  # generates a decimal number between 0 and 1

    if r < 1/6:
        return 1
    elif r < 2/6:
        return 2
    elif r < 3/6:
        return 3
    elif r < 4/6:
        return 4
    elif r < 5/6:
        return 5
    else:
        return 6


def simulate_dice_rolls(num_rolls=1000):
    """Roll the dice num_rolls times and record the results."""
    face_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

    for _ in range(num_rolls):
        face = roll_dice()
        face_counts[face] += 1

    return face_counts


def display_results(face_counts, num_rolls=1000):
    """Display the results of the simulation."""
    print("=" * 45)
    print(f"   DICE ROLL SIMULATION — {num_rolls} Rolls")
    print("=" * 45)
    print(f"{'Face':<10} {'Count':<10} {'Frequency':<12} {'Expected'}")
    print("-" * 45)

    expected = num_rolls / 6
    for face in range(1, 7):
        count = face_counts[face]
        frequency = (count / num_rolls) * 100
        print(f"Face {face:<5} {count:<10} {frequency:<11.1f}%  {expected:.1f}")

    print("=" * 45)
    print(f"Total rolls: {num_rolls}")
    print(f"Expected per face (theoretical): {expected:.1f} ({100/6:.1f}%)")


# ── Main ──────────────────────────────────────────
if __name__ == "__main__":
    NUM_ROLLS = 1000

    print("\nRolling the dice...\n")
    results = simulate_dice_rolls(NUM_ROLLS)
    display_results(results, NUM_ROLLS)
