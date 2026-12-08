import getpass
import string

COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678",
    "qwerty", "admin", "letmein", "welcome"
}

def check_password(password):
    score = 0
    advice = []

    # Length
    if len(password) >= 12:
        score += 1
    else:
        advice.append("Use at least 12 characters.")

    # Character types
    if any(ch.islower() for ch in password):
        score += 1
    else:
        advice.append("Add lowercase letters (a-z).")

    if any(ch.isupper() for ch in password):
        score += 1
    else:
        advice.append("Add uppercase letters (A-Z).")

    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        advice.append("Add numbers (0-9).")

    if any(ch in string.punctuation for ch in password):
        score += 1
    else:
        advice.append("Add a special character (such as !, @, or #).")

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        advice.append("Avoid common passwords such as password123 or qwerty.")

    # Long run of the same character
    if any(password[i] == password[i + 1] == password[i + 2] == password[i + 3]
           for i in range(len(password) - 3)):
        advice.append("Avoid repeating the same character 4 or more times.")

    # Rating
    if password.lower() in COMMON_PASSWORDS or any(
        password[i] == password[i + 1] == password[i + 2] == password[i + 3]
        for i in range(len(password) - 3)
    ):
        rating = "Weak"
    elif score >= 5 and len(password) >= 12:
        rating = "Strong"
    elif score >= 3:
        rating = "Medium"
    else:
        rating = "Weak"

    return rating, advice

def main():
    password = getpass.getpass("Enter password (hidden): ")
    rating, advice = check_password(password)

    print("\nPassword rating:", rating)
    if advice:
        print("Advice:")
        for item in advice:
            print("-", item)
    else:
        print("Good job! The password meets all the checks.")

    # Do not print or save the password.

if __name__ == "__main__":
    main()
