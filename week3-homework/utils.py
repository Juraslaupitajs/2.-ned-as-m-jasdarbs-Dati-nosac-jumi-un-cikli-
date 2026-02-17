
# =========================
# Virkņu funkcijas
# =========================

def capitalize(text):
    # Funkcija, kas pārvērš pirmo burtu lielo
    if not isinstance(text, str):  # Validācija: text jābūt string
        raise TypeError("text must be a string")
    if not text:  # Ja tukša virkne
        return ""
    return text[0].upper() + text[1:]  # Pirmais burts lielais + pārējie kā bija


def truncate(text, max_len=20):
    # Funkcija, kas apgriež virkni līdz max_len un pievieno "..." ja nepieciešams
    if not isinstance(text, str):  # Validācija: text jābūt string
        raise TypeError("text must be a string")
    if not isinstance(max_len, int) or max_len < 1:  # Validācija max_len
        raise ValueError("max_len must be positive integer")
    if len(text) <= max_len:  # Ja virkne īsāka par max_len, atgriež visu
        return text
    return text[:max_len] + "..."  # Apgriež līdz max_len un pievieno "..."


def count_words(text):
    # Funkcija, kas saskaita vārdus tekstā
    if not isinstance(text, str):  # Validācija: text jābūt string
        raise TypeError("text must be a string")
    return len(text.split())  # Split atstarpēs → saskaita vārdus


# =========================
# Skaitļu funkcijas
# =========================

def clamp(num, low, high):
    # Funkcija, kas ierobežo skaitli noteiktajā diapazonā
    if not isinstance(num, (int, float)):  # Validācija
        raise TypeError("num must be int or float")
    if low > high:  # Validācija diapazonam
        raise ValueError("low cannot be greater than high")
    return max(low, min(num, high))  # Atgriež ierobežotu vērtību


def is_prime(num):
    # Funkcija, kas pārbauda vai skaitlis ir pirmskaitlis
    if not isinstance(num, int):  # Validācija: jābūt integer
        raise TypeError("num must be an integer")
    if num < 2:  # Skaitļi < 2 nav pirmskaitļi
        return False
    for i in range(2, int(num**0.5)+1):  # Pārbauda dalāmību līdz kvadrātsaknei
        if num % i == 0:  # Ja dalās bez atlikuma → nav pirmskaitlis
            return False
    return True  # Ja nedalās nevienā → pirmskaitlis


def factorial(n):
    # Funkcija, kas aprēķina n!
    if not isinstance(n, int):  # Validācija: jābūt integer
        raise TypeError("n must be an integer")
    if n < 0:  # Faktoriālis definēts tikai n >= 0
        raise ValueError("n must be >= 0")
    result = 1  # Sākuma vērtība
    for i in range(1, n+1):  # Reizinām visus skaitļus no 1 līdz n
        result *= i
    return result  # Atgriež faktoriāli


# =========================
# Sarakstu funkcijas
# =========================

def total(numbers):
    # Funkcija, kas aprēķina saraksta elementu summu
    if not isinstance(numbers, list):  # Validācija: jābūt list
        raise TypeError("numbers must be a list")
    s = 0  # Sākuma summa
    for n in numbers:  # Iterē caur sarakstu
        if not isinstance(n, (int, float)):  # Validācija katram elementam
            raise TypeError("all elements must be int or float")
        s += n  # Pieskaita elementu summai
    return s  # Atgriež summu


def average(numbers):
    # Funkcija, kas aprēķina saraksta aritmētisko vidējo
    if not isinstance(numbers, list):  # Validācija: jābūt list
        raise TypeError("numbers must be a list")
    if not numbers:  # Tukšs saraksts → kļūda
        raise ValueError("numbers list cannot be empty")
    return total(numbers) / len(numbers)  # Vidējais = summa / skaits


# =========================
# Demonstrācijas bloks
# =========================

if __name__ == "__main__":
    # Šis bloks tiek izpildīts tikai, ja fails tiek palaists tieši
    print("=== Virkņu funkcijas ===")
    print("capitalize:", capitalize("hello"))  # Demonstrācija capitalize
    print("truncate:", truncate("This is a very long string that will be truncated", 15))  # truncate demo
    print("count_words:", count_words("Hello world, this is Python"))  # count_words demo

    print("\n=== Skaitļu funkcijas ===")
    print("clamp:", clamp(15, 0, 10))  # clamp demo
    print("is_prime(7):", is_prime(7))  # is_prime demo
    print("is_prime(10):", is_prime(10))
    print("factorial(5):", factorial(5))  # factorial demo

    print("\n=== Sarakstu funkcijas ===")
    nums = [1, 2, 3, 4, 5]  # Demo saraksts
    print("total:", total(nums))  # total demo
    print("average:", average(nums))  # average demo
