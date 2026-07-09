import re
import math

# Load common passwords
def load_common_passwords():
    try:
        with open("common_passwords.txt", "r") as file:
            return set(line.strip().lower() for line in file)
    except FileNotFoundError:
        return set()

COMMON_PASSWORDS = load_common_passwords()


def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)


def check_password(password):

    score = 0
    suggestions = []

    length = len(password)

    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_digit = bool(re.search(r"[0-9]", password))
    has_special = bool(re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password))

    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if has_upper:
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if has_lower:
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if has_digit:
        score += 1
    else:
        suggestions.append("Add numbers.")

    if has_special:
        score += 2
    else:
        suggestions.append("Add special characters.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.append("This password is very common. Choose another.")

    entropy = calculate_entropy(password)

    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "entropy": entropy,
        "length": length,
        "uppercase": has_upper,
        "lowercase": has_lower,
        "digits": has_digit,
        "special": has_special,
        "suggestions": suggestions
    }


def display(result):

    print("\n========== PASSWORD REPORT ==========")
    print(f"Strength      : {result['strength']}")
    print(f"Score         : {result['score']}/7")
    print(f"Entropy       : {result['entropy']} bits")
    print(f"Length        : {result['length']}")

    print("\nCriteria")
    print("------------------------")
    print(f"Uppercase     : {result['uppercase']}")
    print(f"Lowercase     : {result['lowercase']}")
    print(f"Digits        : {result['digits']}")
    print(f"Special Chars : {result['special']}")

    print("\nSuggestions")
    print("------------------------")

    if result["suggestions"]:
        for s in result["suggestions"]:
            print("•", s)
    else:
        print("Excellent password!")

    print("======================================")


if __name__ == "__main__":

    password = input("Enter Password: ")

    report = check_password(password)

    display(report)