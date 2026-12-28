import random


def attempts_word(count):
    """Подбирает форму слова: за 1 попытку, за 2 попытки, за 5 попыток."""
    if count % 10 == 1 and count % 100 != 11:
        return "попытку"
    if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14):
        return "попытки"
    return "попыток"


def play_round():
    attempts = 0
    random_sub = random.randint(1, 100)

    while True:
        try:
            answer = int(input("Введите число от 1 до 100: "))
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if answer < 1 or answer > 100:
            print("Число должно быть от 1 до 100")
            continue
        attempts += 1
        if answer > random_sub:
            print("Не угадали, берите меньше")
        elif answer < random_sub:
            print("Не угадали, берите больше")
        else:
            print(f"Молодец! Вы справились за {attempts} {attempts_word(attempts)}!")
            break


def ask_play_again():
    while True:
        reply = input("Сыграть ещё? (да/нет): ").strip().lower()
        if reply in ("да", "д"):
            return True
        if reply in ("нет", "н"):
            return False
        print("Введите «да» или «нет»")


if __name__ == "__main__":
    while True:
        play_round()
        if not ask_play_again():
            print("Спасибо за игру!")
            break
