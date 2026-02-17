
# Spēles loģikas funkcijas — nav input/print

import random  # nejaušo skaitļu ģenerēšanai

def generate_secret(low=1, high=100):
    """Ģenerē nejaušu skaitli starp low un high.

    Args:
        low (int, optional): minimālais skaitlis. Default 1
        high (int, optional): maksimālais skaitlis. Default 100

    Returns:
        int: nejaušais skaitlis

    Example:
        >>> generate_secret(1, 10)
        7
    """
    return random.randint(low, high)  # atgriež random integer


def check_guess(guess, secret):
    """Salīdzina minējumu ar slepeno skaitli.

    Args:
        guess (int): lietotāja minējums
        secret (int): slepenais skaitlis

    Returns:
        str: "correct", "too_high" vai "too_low"

    Example:
        >>> check_guess(5, 7)
        'too_low'
    """
    if guess == secret:
        return "correct"
    elif guess > secret:
        return "too_high"
    else:
        return "too_low"


def is_game_over(attempts, max_attempts=10):
    """Pārbauda, vai spēle ir beigusies (mēģinājumu limitu dēļ).

    Args:
        attempts (int): jau izdarīto mēģinājumu skaits
        max_attempts (int, optional): maksimālais mēģinājumu skaits. Default 10

    Returns:
        bool: True ja beigusies, False citādi

    Example:
        >>> is_game_over(5, 10)
        False
        >>> is_game_over(10, 10)
        True
    """
    return attempts >= max_attempts


# Demonstrācijas bloks
if __name__ == "__main__":
    secret = generate_secret(1, 20)
    print("Slepenais skaitlis:", secret)
    print("Check 5:", check_guess(5, secret))
    print("Game over test:", is_game_over(3, max_attempts=3))
