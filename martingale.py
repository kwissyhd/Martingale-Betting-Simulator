import random

def spin_wheel():
    # This will return True for a win (Red) and False for a loss(Black/Green)

    return random.random() < (18 / 38)

for i in range(5):
    print(spin_wheel())
