
# Galvenā spēles loģika, izmantojot game_logic.py un ui.py

from game_logic import generate_secret, check_guess, is_game_over
from ui import get_player_guess, show_hint, show_game_over, ask_play_again

def play_round():
    """Viena spēles raunda loģika."""
    secret = generate_secret()  # Ģenerē slepeno skaitli
    attempts = 0  # Sākuma mēģinājumu skaits

    while not is_game_over(attempts):
        guess = get_player_guess()  # Lietotāja minējums
        if guess is None:  # Ja nederīgs ievads
            continue  # pieprasa vēlreiz

        attempts += 1  # Palielina mēģinājumu skaitu
        result = check_guess(guess, secret)  # Salīdzina ar slepeno skaitli

        if result == "correct":
            show_game_over(secret, attempts, won=True)
            return  # Raunds beidzas
        show_hint(result)  # Parāda padomu

    # Ja iziet no cikla → spēle beigusies (mēģinājumu limitu dēļ)
    show_game_over(secret, attempts, won=False)


if __name__ == "__main__":
    # Spēles galvenais loop — replay opcija
    while True:
        play_round()  # Spēlē raundu
        if not ask_play_again():  # Ja nevēlas atkārtot
            print("Paldies par spēli!")
            break
