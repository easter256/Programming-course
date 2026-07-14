LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\","`", "~"]


def word_in_file(word, filename, case_sensitive=False):
    word_to_check = word if case_sensitive else word.lower()
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            candidate = line.strip()
            if not candidate:
                continue
            candidate = candidate if case_sensitive else candidate.lower()
            if word_to_check == candidate:
                return True
    return False


def word_has_character(word, character_list):
    return any(letter in character_list for letter in word)


def word_complexity(word):
    complexity = 0
    if word_has_character(word, LOWER):
        complexity += 1
    if word_has_character(word, UPPER):
        complexity += 1
    if word_has_character(word, DIGITS):
        complexity += 1
    if word_has_character(word, SPECIAL):
        complexity += 1
    return complexity


def validate_password(password, banned_filename="toppasswords.txt"):
    issues = []
    if len(password) < 8:
        issues.append("Password must be at least 8 characters long.")
    if not word_has_character(password, LOWER):
        issues.append("Password must include a lowercase letter.")
    if not word_has_character(password, UPPER):
        issues.append("Password must include an uppercase letter.")
    if not word_has_character(password, DIGITS):
        issues.append("Password must include a digit.")
    if not word_has_character(password, SPECIAL):
        issues.append("Password must include a special character.")
    if any(ch.isspace() for ch in password):
        issues.append("Password must not contain whitespace.")
    if word_in_file(password, banned_filename, case_sensitive=False):
        issues.append("Password is too common or banned.")
    return issues


def password_strength(password, min_length=10, strong_length=16, banned_filename="toppasswords.txt", dictionary_filename="wordlist.txt"):
    if word_in_file(password, dictionary_filename, case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        return 0

    if word_in_file(password, banned_filename, case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0

    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1

    if len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5

    complexity = word_complexity(password)
    strength = 1 + complexity
    print(f"Password strength: {strength}")
    return strength


def main():
    while True:
        password = input("Enter Password (or 'q' to quit): ")
        if password.lower() == "q":
            print("Exiting password tester.")
            break
        strength = password_strength(password)
        print(f"Strength result: {strength}")
        print()


if __name__ == "__main__":
    main()
