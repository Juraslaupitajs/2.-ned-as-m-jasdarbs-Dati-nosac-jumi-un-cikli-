import sys  # Importē sys moduli, lai piekļūtu komandrindas argumentiem

def main():  # Definē galveno funkciju

    # Pārbauda, vai lietotājs ir norādījis skaitli N
    if len(sys.argv) < 2:  # Ja nav padots arguments
        print("Kļūda: lūdzu norādi skaitli N.")  # Izvada kļūdas ziņojumu
        print("Lietošana: python fizzbuzz.py 25")  # Parāda pareizu lietošanu
        return  # Pārtrauc programmas izpildi

    # Mēģina pārveidot argumentu par veselu skaitli
    try:
        N = int(sys.argv[1])  # Pārvērš pirmo argumentu par int
    except ValueError:  # Ja tas nav skaitlis
        print("Kļūda: N jābūt veselam skaitlim.")  # Izvada kļūdu
        return  # Pārtrauc izpildi

    # Definē dalītājus un tiem atbilstošos vārdus (viegli paplašināms)
    rules = {          # Izveido vārdnīcu
        3: "Fizz",     # Ja dalās ar 3 → "Fizz"
        5: "Buzz",     # Ja dalās ar 5 → "Buzz"
        7: "Jazz"      # Bonuss: ja dalās ar 7 → "Jazz"
    }

    # Cikls no 1 līdz N (ieskaitot)
    for i in range(1, N + 1):

        output = ""  # Tukša virkne, kur uzkrāt rezultātu

        # Pārbauda dalāmību ar visiem noteikumiem
        for divisor, word in rules.items():  # Iet cauri vārdnīcas pāriem
            if i % divisor == 0:  # Ja skaitlis dalās ar divisor
                output += word  # Pievieno atbilstošo vārdu

        # Ja nav neviena atbilstoša dalītāja
        if output == "":
            print(i)  # Izvada pašu skaitli
        else:
            print(output)  # Izvada sakombinēto tekstu (piem., FizzBuzz)

# Pārbauda, vai fails tiek palaists tieši (nevis importēts kā modulis)
if __name__ == "__main__":
    main()  # Izsauc galveno funkciju
