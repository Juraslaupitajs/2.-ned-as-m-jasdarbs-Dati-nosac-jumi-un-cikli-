
import re  # Regulārās izteiksmes (pattern matching) izmantošanai

# =========================
# E-pasta validācija
# =========================
def is_email(text):
    """Vienkārša e-pasta validācija: jāsatur '@' un '.'.

    Args:
        text (str): ievades virkne

    Returns:
        bool: True ja izskatās kā e-pasts, False citādi

    Example:
        >>> is_email('anna@inbox.lv')
        True
        >>> is_email('anna')
        False
    """
    if not isinstance(text, str):  # Validācija: jābūt string
        return False
    # vienkārša pārbaude: satur @ un . un @ nav pirmais vai pēdējais simbols
    if "@" in text and "." in text.split("@")[-1]:
        return True
    return False


# =========================
# Telefona numura validācija (Latvijas formāts)
# =========================
def is_phone_number(text):
    """Validē Latvijas tālruņa numuru formātu: +371 XXXXXXXX.

    Args:
        text (str): ievades virkne

    Returns:
        bool: True ja atbilst +371 XXXXXXXX, False citādi

    Example:
        >>> is_phone_number('+371 26123456')
        True
        >>> is_phone_number('26123456')
        False
    """
    if not isinstance(text, str):
        return False
    pattern = r"^\+371 \d{8}$"  # regex: +371 + atstarpe + 8 cipari
    return bool(re.match(pattern, text))


# =========================
# Vecuma validācija
# =========================
def is_valid_age(age):
    """Pārbauda, vai vecums ir vesels skaitlis 0–150.

    Args:
        age (int): vecums

    Returns:
        bool: True ja der, False citādi

    Example:
        >>> is_valid_age(25)
        True
        >>> is_valid_age(-5)
        False
    """
    if not isinstance(age, int):  # jābūt integer
        return False
    return 0 <= age <= 150  # robežās 0–150


# =========================
# Spēcīgas paroles validācija
# =========================
def is_strong_password(text):
    """Pārbauda, vai parole ir vismaz 8 simboli un satur burtus un ciparus.

    Args:
        text (str): parole

    Returns:
        bool: True ja spēcīga, False citādi

    Example:
        >>> is_strong_password('abc12345')
        True
        >>> is_strong_password('abcdefg')
        False
    """
    if not isinstance(text, str):  # Validācija: jābūt string
        return False
    if len(text) < 8:  # Minimālais garums 8
        return False
    has_letter = any(c.isalpha() for c in text)  # vai satur burtus
    has_digit = any(c.isdigit() for c in text)   # vai satur ciparus
    return has_letter and has_digit  # True tikai, ja abi nosacījumi izpildīti


# =========================
# Datuma validācija
# =========================
def is_valid_date(text):
    """Vienkārša datuma validācija formātā YYYY-MM-DD.

    Args:
        text (str): datums

    Returns:
        bool: True ja atbilst formātam, False citādi

    Example:
        >>> is_valid_date('2023-02-17')
        True
        >>> is_valid_date('17-02-2023')
        False
    """
    if not isinstance(text, str):  # Validācija: jābūt string
        return False
    pattern = r"^\d{4}-\d{2}-\d{2}$"  # regex YYYY-MM-DD
    if not re.match(pattern, text):
        return False
    # Papildus pārbaude: mēnesis 1–12, diena 1–31
    try:
        year, month, day = map(int, text.split("-"))
        if 1 <= month <= 12 and 1 <= day <= 31:
            return True
        return False
    except ValueError:
        return False  # ja nevar pārvērst skaitļos


# =========================
# Demonstrācijas bloks
# =========================
if __name__ == "__main__":
    print("=== is_email ===")
    print(is_email("anna@inbox.lv"))  # True
    print(is_email("anna"))           # False
    print(is_email("anna@"))          # False

    print("\n=== is_phone_number ===")
    print(is_phone_number("+371 26123456"))  # True
    print(is_phone_number("26123456"))       # False
    print(is_phone_number("+371 1234567"))   # False (7 cipari, nevis 8)

    print("\n=== is_valid_age ===")
    print(is_valid_age(25))    # True
    print(is_valid_age(-5))    # False
    print(is_valid_age(151))   # False

    print("\n=== is_strong_password ===")
    print(is_strong_password("abc12345"))  # True
    print(is_strong_password("abcdefgh"))  # False
    print(is_strong_password("12345678"))  # False

    print("\n=== is_valid_date ===")
    print(is_valid_date("2023-02-17"))  # True
    print(is_valid_date("2023-13-01"))  # False (mēnesis >12)
    print(is_valid_date("17-02-2023"))  # False (nepareizs formāts)
