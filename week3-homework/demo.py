

from utils import capitalize, truncate, count_words, clamp, is_prime, factorial, total, average
from validator import is_email, is_phone_number, is_valid_age, is_strong_password, is_valid_date

# =========================
# Utils demonstrācija
# =========================
print("=== Utils demonstrācija ===")

# Capitalize: pirmais burts lielais
text = "hello"
result = capitalize(text)
print(f"capitalize('{text}') -> '{result}'")  # 'Hello'

# Truncate: apgriež tekstu
text2 = "Šis ir ļoti garš teikums, ko gribam apgriezt."
result2 = truncate(text2, max_len=20)
print(f"truncate('{text2}', 20) -> '{result2}'")  # 'Šis ir ļoti garš ...'

# Count words: skaita vārdus
text3 = "viens divi trīs"
word_count = count_words(text3)
print(f"count_words('{text3}') -> {word_count}")  # 3

# Clamp: ierobežo skaitli starp 0 un 10
num = 15
clamped = clamp(num, 0, 10)
print(f"clamp({num}, 0, 10) -> {clamped}")  # 10

# is_prime: pārbauda pirmskaitli
num2 = 17
prime_check = is_prime(num2)
print(f"is_prime({num2}) -> {prime_check}")  # True

# Average: vidējais
numbers = [10, 20, 30]
avg = average(numbers)
print(f"average({numbers}) -> {avg}")  # 20.0

# Factorial: mēģinājums ar negatīvu skaitli
try:
    fac = factorial(-1)
    print(f"factorial(-1) -> {fac}")
except ValueError as e:
    print(f"factorial(-1) -> ValueError: {e}")  # n nevar būt negatīvs

# =========================
# Validators demonstrācija
# =========================
print("\n=== Validators demonstrācija ===")

# is_email: pareizs e-pasts
email1 = "test@test.lv"
print(f"is_email('{email1}') -> {is_email(email1)}")  # True

# is_email: nepareizs e-pasts
email2 = "test"
print(f"is_email('{email2}') -> {is_email(email2)}")  # False

# is_strong_password: pārāk īsa parole
pwd = "abc"
print(f"is_strong_password('{pwd}') -> {is_strong_password(pwd)}")  # False

# is_phone_number: pareizs LV formāts
phone = "+371 26123456"
print(f"is_phone_number('{phone}') -> {is_phone_number(phone)}")  # True

# is_valid_date: nepareizs datums
date = "2025-13-01"
print(f"is_valid_date('{date}') -> {is_valid_date(date)}")  # False
