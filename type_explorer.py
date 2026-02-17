# Uzdevums 1

# Pamat tipi MAINĪGIE
teksts = "Sveiks, Juri" # str (string – teksts),Izmanto teksta glabāšanai.Raksta pēdiņās,Piemēri: "Sveiki", "123" (tas ir teksts, nevis skaitlis)
skaitlis = 42              # int (integer – vesels skaitlis).Izmanto veseliem skaitļiem.Bez komata
decimals = 3.14            # float (decimālskaitlis). Izmanto skaitļiem ar komatu. Izmanto punktu (.) nevis komatu,Piemēri: 3.14, 0.5, -2.7
patiesiba = True           #  bool (loģiskā vērtība)Ir tikai divas vērtības:True (patiesi) False (aplami),Parasti izmanto nosacījumos (if teikumos).
nekas = None               #  None (nav vērtības),Nozīmē, ka nav piešķirta nekāda vērtība.Lieto, ja mainīgajam vēl nav vērtības.Tas nav tas pats, kas 0 vai tukšs teksts

# Izvadām vērtību un tās tipu
print(teksts, type(teksts))
print(skaitlis, type(skaitlis))
print(decimals, type(decimals))
print(patiesiba, type(patiesiba))
print(nekas, type(nekas))


print("\n=== VIRKŅU SAVIENOŠANA ===")

# Virkņu savienošana — Python neveic automātisku tipu konversiju. Python uzsver skaidrību
# Automātiska konversija var radīt neparedzamas kļūdas
print("5" + "3")            # "53" (virkņu savienošana)

# print("5" + 3)            # TypeError! Python nepieļauj dažādu tipu saskaitīšanu

print(int("5") + 3)         # 8  Šo sauc par explicit conversion.


print("\n=== ROBEŽGADĪJUMI KONVERSIJĀ ===")

# print(int("abc"))         # ValueError — nederīga konversija
# Risinājums: izmantot try/except

try:
    print(int("abc"))
except ValueError:
    print("Neizdevās pārveidot 'abc' par int (ValueError)")

print(float("3.14"))        # 3.14



#Python izmanto iekšēju noteikumu kopu, kas nosaka, kas ir True vai False.
print("\n=== TRUTHY / FALSY PIEMĒRI ===")

print(bool(""))             # False (tukša virkne)
print(bool(" "))            # True (atstarpe ir simbols!)
print(bool("0"))            # True  — jebkura netukša virkne ir True
print(bool(0))              # False
print(bool([]))             # False (tukšs saraksts)
print(bool(None))           # False

# bool ir int apakšklase
#True = 1
#False = 0
#True + True ir 2
#True * 10  ir 10
print(True + True)          # 2 Kāpēc True + True == 2?


print("\n=== JAUKTĀ ARITMĒTIKA ===")

print(True * 10)            # 10 (True ir 1)
print(False + 5)            # 5  (False ir 0)
print(10 / True)            # 10.0


print("\n=== SKAITĻU PĀRVEIDOŠANA ===")

print(int(3.86))            # 3 (nenotiek apaļošana, tikai nogriež daļu aiz komata)

# print(int("3.14"))        # ValueError! jo int nevar tieši pārvērst decimālu virkni

try:
    print(int("3.14"))
except ValueError:
    print("Nevar tieši pārvērst '3.14' par int (ValueError)")

print(int(float("3.14")))   # 3
print(float("1e3"))         # 1000.0 (zinātniskais pieraksts)


print("\n=== INTERESANTI GADĪJUMI ===")

print(0.1 + 0.2 == 0.3)     # False — peldošā komata precizitātes kļūda
print(0.1 + 0.2)            # 0.30000000000000004

# Python izmanto IEEE 754 standartu,
# un daži decimālie skaitļi bināri nav precīzi reprezentējami.

print(round(2.5))           # 2
print(round(3.5))           # 4

# Python izmanto "banker's rounding" (round to even)
# 2.5 noapaļojas uz tuvāko pāra skaitli tāpec rezultāts ir(2)
# 3.5 noapaļojas uz tuvāko pāra skaitli tāpec rezultāts ir(4)
