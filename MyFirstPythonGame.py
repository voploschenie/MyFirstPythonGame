import random

while True:
    attempts = 0
    random_sub = random.randint(1, 100)

    while True:
        try:
            answer = int(input("Enter a number between 1 and 100: "))
        except ValueError:
            print("You must enter an integer")
            continue
        attempts += 1
        if answer > random_sub:
            print("Не угадали, берите меньше")
        elif answer < random_sub:
            print("не угадали, берите больше")
        elif answer == random_sub:
            print("Молодец! Ты справился за:", attempts, "попыток!")
            break