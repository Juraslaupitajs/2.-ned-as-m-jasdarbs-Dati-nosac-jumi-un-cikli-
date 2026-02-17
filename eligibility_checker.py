
# Uzdevums 3: Atbilstības pārbaudītājs
# Šī programma nosaka, vai persona var balsot, īrēt auto, saņemt senioru vai studentu atlaidi

# =========================
# FUNKCIJAS IEVADES APSTRĀDEI
# =========================

def get_int_input(prompt):  # Funkcija drošai vesela skaitļa ievadei
    """Pieprasa ievadi un pārvērš par int, pārbauda negatīvu vecumu"""
    try:
        value = int(input(prompt))  # Pieprasa ievadi un pārvērš par int
        if value < 0:               # Ja vecums negatīvs
            print("Kļūda: vecums nevar būt negatīvs!")  # Informē lietotāju
            return None              # Atgriež None, lai signalizētu kļūdu
        return value                 # Atgriež ievadīto skaitli
    except ValueError:               # Ja ievade nav skaitlis
        print("Kļūda: jāievada skaitliska vērtība!")  # Informē lietotāju
        return None                   # Atgriež None

def get_bool_input(prompt):          # Funkcija J/N ievades pārvēršanai uz bool
    """Pārvērš 'j' → True un 'n' → False"""
    value = input(prompt).strip().lower()  # Ievade, noņem atstarpes, pārveido uz mazajiem burtiem
    if value == "j":                       # Ja lietotājs ievada "j"
        return True                        # Atgriež True
    elif value == "n":                     # Ja lietotājs ievada "n"
        return False                       # Atgriež False
    else:                                  # Ja ievadīts kas cits
        print("Kļūda: jāievada 'j' vai 'n'!")  # Informē lietotāju
        return None                         # Atgriež None

# =========================
# GALVENĀ PROGRAMMA
# =========================

age = get_int_input("Ievadi vecumu: ")  # Pieprasa lietotājam vecumu
if age is None:                          # Ja ievade nederīga
    exit()                                # Beidz programmu

has_license = get_bool_input("Vai ir autovadītāja apliecība? (j/n): ")  # Autovadītāja apliecības statuss
if has_license is None:                 # Ja ievade nederīga
    exit()                               # Beidz programmu

is_student = get_bool_input("Vai ir students? (j/n): ")  # Student status
if is_student is None:                 # Ja ievade nederīga
    exit()                               # Beidz programmu

is_veteran = get_bool_input("Vai ir veterāns? (j/n): ")  # Veterāna statuss
if is_veteran is None:                  # Ja ievade nederīga
    exit()                               # Beidz programmu

print("\n---\n")  # Atstarpes izvadē, lai padarītu rezultātu lasāmāku

# =========================
# LOĢISKĀS IZTEIKSMES
# =========================

can_vote = age >= 18                   # Balsošana: vecums ≥ 18
can_rent_car = age >= 21 and has_license  # Auto īre: vecums ≥ 21 AND ir apliecība
senior_discount = age >= 65 or is_veteran  # Senioru atlaide: vecums ≥ 65 OR veterāns
student_discount = (16 <= age <= 26) and is_student  # Studentu atlaide: 16 ≤ vecums ≤ 26 AND students

# =========================
# REZULTĀTU IZVADES
# =========================

def yes_no(value):                     # Funkcija, kas True/False pārvērš Jā/Nē ar simboliem
    return "Jā ✓" if value else "Nē ✗" # Ja True → "Jā ✓", ja False → "Nē ✗"

print(f"Balsošana:        {yes_no(can_vote)}")         # Izvada balsotāja statusu
print(f"Auto īre:         {yes_no(can_rent_car)}")    # Izvada auto īres statusu
print(f"Senioru atlaide:   {yes_no(senior_discount)}") # Izvada senioru atlaides statusu
print(f"Studentu atlaide:  {yes_no(student_discount)}")# Izvada studentu atlaides statusu
