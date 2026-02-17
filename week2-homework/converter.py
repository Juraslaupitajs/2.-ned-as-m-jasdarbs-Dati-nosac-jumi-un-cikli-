
# Uzdevums 2: Vienību konvertors   

# =========================
# KONSTANTES
# =========================

KM_TO_MI = 0.621371        # Konstante: 1 kilometrs = 0.621371 jūdzes
KG_TO_LB = 2.20462         # Konstante: 1 kilograms = 2.20462 mārciņas
L_TO_GAL = 0.264172        # Konstante: 1 litrs = 0.264172 galoni
USD_TO_EUR = 0.84235020    # Konstante: 1 dolārs = 0.84235020 eiro

# Konstantes raksta LIELAJOS BURTOS pēc Python konvencijas.
# Tas signalizē, ka šīs vērtības programmā netiek mainītas.


# =========================
# FUNKCIJA DROŠAI SKAITĻA IEVADEI
# =========================

def get_float_input(prompt):      # Definē funkciju, kas pieprasa skaitlisku ievadi
    try:                          # Mēģinām izpildīt riskantu darbību
        return float(input(prompt))  # Parādām tekstu un pārvēršam ievadi par float
    except ValueError:            # Ja konvertēšana uz float neizdodas
        print("Kļūda: jāievada skaitliska vērtība!")  # Izvadām kļūdas ziņojumu
        return None               # Atgriežam None, lai signalizētu kļūdu

# Šī funkcija novērš programmas “nokrišanu” pie nepareizas ievades.


# =========================
# GALVENĀ PROGRAMMA
# =========================

print("Izvēlies konversiju:")     # Izdrukā izvēlnes virsrakstu
print("1) km <-> mi")             # 1. izvēles opcija
print("2) kg <-> lb")             # 2. izvēles opcija
print("3) L  <-> gal")            # 3. izvēles opcija
print("4) USD <-> EUR")           # 4. izvēles opcija

choice = input("> ")              # Lietotājs ievada izvēli (vienmēr string tips)

# ===== 1. KONVERSIJAS VEIDS =====

if choice == "1":                 # skaitlis 1 Ja izvēlēts kilometri ↔ jūdzes
    print("Virziens: 1) km -> mi  2) mi -> km")  # Izvēlamies virzienu
    direction = input("> ")       # Lietotāja izvēlētais virziens

    value = get_float_input("Ievadi vērtību: ")  # Iegūstam skaitli
    if value is None:             # Ja ievade nebija derīga
        exit()                    # Beidzam programmu

    if direction == "1":          # Ja km → mi
        result = value * KM_TO_MI # Sareizinām ar konversijas koeficientu
        print(f"{value:.2f} km = {result:.2f} mi")  # Formatēts rezultāts
    elif direction == "2":        # Ja mi → km
        result = value / KM_TO_MI # Dalām ar to pašu konstanti
        print(f"{value:.2f} mi = {result:.2f} km")
    else:                         # Ja ievadīts nepareizs virziens
        print("Nepareiza virziena izvēle!")

# ===== 2. KONVERSIJAS VEIDS =====

elif choice == "2":               # Ja izvēlēts kilogrami ↔ mārciņas
    print("Virziens: 1) kg -> lb  2) lb -> kg")
    direction = input("> ")

    value = get_float_input("Ievadi vērtību: ")
    if value is None:
        exit()

    if direction == "1":          # kg → lb
        result = value * KG_TO_LB
        print(f"{value:.2f} kg = {result:.2f} lb")
    elif direction == "2":        # lb → kg
        result = value / KG_TO_LB
        print(f"{value:.2f} lb = {result:.2f} kg")
    else:
        print("Nepareiza virziena izvēle!")

# ===== 3. KONVERSIJAS VEIDS =====

elif choice == "3":               # Ja izvēlēts litri ↔ galoni
    print("Virziens: 1) L -> gal  2) gal -> L")
    direction = input("> ")

    value = get_float_input("Ievadi vērtību: ")
    if value is None:
        exit()

    if direction == "1":          # L → gal
        result = value * L_TO_GAL
        print(f"{value:.2f} L = {result:.2f} gal")
    elif direction == "2":        # gal → L
        result = value / L_TO_GAL
        print(f"{value:.2f} gal = {result:.2f} L")
    else:
        print("Nepareiza virziena izvēle!")

# ===== 4. KONVERSIJAS VEIDS =====

elif choice == "4":               # Ja izvēlēts dolāri ↔ eiro
    print("Virziens: 1) USD -> EUR  2) EUR -> USD")
    direction = input("> ")

    value = get_float_input("Ievadi vērtību: ")
    if value is None:
        exit()

    if direction == "1":          # USD → EUR
        result = value * USD_TO_EUR
        print(f"{value:.2f} USD = {result:.2f} EUR")
    elif direction == "2":        # EUR → USD
        result = value / USD_TO_EUR
        print(f"{value:.2f} EUR = {result:.2f} USD")
    else:
        print("Nepareiza virziena izvēle!")

else:
    print("Nepareiza izvēle!")    # Ja lietotājs ievada 5, abc utt.
