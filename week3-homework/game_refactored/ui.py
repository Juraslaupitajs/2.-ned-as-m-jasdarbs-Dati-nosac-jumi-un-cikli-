# ui.py
# Lietotāja interfeisa funkcijas: input/print, bez loģikas

from validator import is_valid_age  # var importēt, piemēram, no validators
# (var izmantot citu validāciju, ja nepieciešams)

def get_player_guess():
    """Pieprasa lietotājam ievadīt minējumu un validē, ka tas ir int.

    Returns:
        int vai None: ja derīgs skaitlis, atgriež int; citādi None
    """
    try:
        guess = int(input("Ievadi minējumu: "))
        return guess
    except ValueError:
        print("Kļūda: jāievada skaitlis!")
        return None


def show_hint(result):
    """Parāda padomu atkarībā no rezultāta.

    Args:
        result (str): "correct", "too_high" vai "too_low"
    """
    if result == "too_high":
        print("Pārāk liels!")
    elif result == "too_low":
        print("Pārāk mazs!")
    # "correct" gadījumā hint nav nepieciešams


def show_game_over(secret, attempts, won):
    """Parāda beigu ziņojumu.

    Args:
        secret (int): slepenais skaitlis
        attempts (int): mēģinājumu skaits
        won (bool): True ja uzvarēja
    """
    if won:
        print(f"Apsveicu! Pareizais skaitlis bija {secret}. Mēģinājumi: {attempts}")
    else:
        print(f"Spēle beigusies. Pareizais skaitlis bija {secret}. Mēģinājumi: {attempts}")


def ask_play_again():
    """Pajautā lietotājam, vai spēlēt vēlreiz.

    Returns:
        bool: True ja jā, False citādi
    """
    response = input("Vai vēlies spēlēt vēlreiz? (j/n): ").lower()
    return response == "j"


# Demonstrācijas bloks
if __name__ == "__main__":
    print("Demo get_player_guess():")
    guess = get_player_guess()
    print("Ievadītais:", guess)
    show_hint("too_low")
    show_game_over(42, 3, won=False)
    print("Play again?", ask_play_again())
