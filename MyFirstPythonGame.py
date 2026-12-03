import random

while True:
    attempts = 0
    random_sub = random.randint(1, 100)

    while True:
        answer = int(input("Введите число: "))
        attempts += 1
        if answer > random_sub:
            print("Не угадали, берите меньше")
        elif answer < random_sub:
            print("не угадали, берите больше")
        elif answer == random_sub:
            print("Молодец! Ты справился за:", attempts, "попыток!")
            break