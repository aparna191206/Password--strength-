# Password Strength Checker

A simple Python program that rates a password as **Weak**, **Medium**, or **Strong** and gives advice.

## Checks

The program checks:
- Length of 12 or more characters
- Lowercase letters
- Uppercase letters
- Numbers
- Special characters
- Common passwords
- Runs of the same character (4 or more)

Each of the first five checks adds 1 point. A password with all five checks and at least 12 characters is rated Strong. A score of 3 or 4 is Medium. A lower score is Weak. Common passwords and passwords with 4 or more repeated characters are rated Weak.

## How to run

1. Install Python 3.
2. Save the program as `password_checker.py`.
3. Open a terminal or command prompt in that folder.
4. Run:

```bash
python password_checker.py
```

The password is entered using `getpass`, so it is hidden while typing. The program does not print or save the password.

## Example test table

Use these sample passwords only for testing; do not use them as your real passwords.

| Test password | Expected rating | Reason |
|---|---|---|
| `password123` | Weak | Common password |
| `abc` | Weak | Too short and missing character types |
| `Hello123456` | Medium | Has uppercase, lowercase and numbers, but is shorter than 12 characters |
| `HelloWorld12` | Medium | Length, lowercase, uppercase and numbers; no special character |
| `Mango!River7Sun` | Strong | 12+ characters and all character types |
| `AAAAaaaa1111!` | Weak | Has 4 repeated characters in a row |

## Privacy

The password is only held in memory while the program runs. It is not printed or written to a file.
