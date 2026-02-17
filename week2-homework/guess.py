import random  # Importē random moduli nejauša skaitļa ģenerēšanai

while True:  # Ārējais cikls – ļauj spēlēt vēlreiz

    slepenais = random.randint(1, 100)  # Ģenerē nejaušu skaitli no 1 līdz 100
    meg = 0  # Skaita mēģinājumus
    max_meg = 10  # Maksimālais mēģinājumu skaits

    print("Es iedomājos skaitli no 1 līdz 100.")  # Informē lietotāju

    while True:  # Iekšējais cikls – pati minēšanas spēle

        if meg >= max_meg:  # Ja sasniegts mēģinājumu limits
            print("Beidzās mēģinājumi!")  # Paziņojums
            print("Pareizais skaitlis bija:", slepenais)  # Parāda pareizo atbildi
            break  # Iziet no iekšējā cikla

        minejums = input("Tavs minējums: ")  # Prasa lietotājam ievadi

        try:
            minejums = int(minejums)  # Mēģina pārvērst ievadi par skaitli
        except ValueError:  # Ja ievade nav skaitlis
            print("Lūdzu ievadi veselu skaitli!")  # Parāda kļūdas ziņojumu
            continue  # Turpina ciklu (nemaina mēģinājumu skaitu)

        meg += 1  # Palielina mēģinājumu skaitu tikai korektai ievadei

        if minejums == slepenais:  # Ja uzminēts pareizi
            print("Apsveicu! Tu uzminēji!")  # Paziņojums
            print("Mēģinājumu skaits:", meg)  # Parāda mēģinājumu skaitu
            break  # Iziet no iekšējā cikla

        elif minejums > slepenais:  # Ja minējums ir par lielu
            print("Par lielu")  # Padoms

        else:  # Ja minējums ir par mazu
            print("Par mazu")  # Padoms

    atbilde = input("Vai gribi spēlēt vēlreiz? (j/n): ")  # Prasa vai spēlēt vēlreiz

    if atbilde.lower() != "j":  # Ja atbilde nav "j"
        print("Paldies par spēli!")  # Atvadu ziņojums
        break  # Iziet no ārējā cikla un beidz programmu
