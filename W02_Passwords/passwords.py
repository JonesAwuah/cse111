LOWER = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
UPPER = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
DIGITS = ["0","1","2","3","4","5","6","7","8","9"]
SPECIAL = ["!","@","#","$","%","^","&","*","(",")","-","_","=","+","[","]","{","}","|",";",":","'",'"',",",".","<",">","?","/","`","~"]

def word_has_character(word, character_list):
    """Checks if the word contains any of the characters in the given list."""
    for ch in word:
        if ch in character_list:
            return True
    return False

def word_complexity(word):
    """Returns a score (0–4) based on types of characters found in the word."""
    score = 0
    if word_has_character(word, LOWER):
        score += 1
    if word_has_character(word, UPPER):
        score += 1
    if word_has_character(word, DIGITS):
        score += 1
    if word_has_character(word, SPECIAL):
        score += 1
    return score

def word_in_file(word, filename, case_sensitive=False):
    """Checks if a word appears in the file. Each line in the file is one word."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                current_word = line.strip()
                if case_sensitive:
                    if word == current_word:
                        return True
                else:
                    if word.lower() == current_word.lower():
                        return True
    except FileNotFoundError:
        print(f"File not found: {filename}")
    return False

def password_strength(password, min_length=10, strong_length=16):
    """Calculates and returns the strength of a password (0–5)."""

# Creative Feature: Added password improvement tips and feedback messages
    if word_in_file(password, "toppasswords.txt", case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        print("Tip: Avoid popular passwords like '123456' or 'password'.")
        return 0

    if word_in_file(password, "wordlist.txt", case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        print("Tip: Try combining unrelated words with numbers or symbols.")
        return 0

    if len(password) < min_length:
        print("Password is too short and is not secure.")
        print("Tip: Use at least 10 characters with a mix of cases and symbols.")
        return 1

    if len(password) > strong_length:
        print("Password is long — length trumps complexity. This is a good password!")
        return 5

    complexity = word_complexity(password)
    strength = 1 + complexity

    if strength >= 4:
        print("Pretty strong password. Good job keeping it complex!")
    elif strength == 3:
        print("Decent password, but you could make it stronger by adding symbols or numbers.")
    elif strength <= 2:
        print("Weak password. Try adding uppercase letters, digits, or special characters.")

    return strength

def main():
    """Main function that allows users to test multiple passwords."""
    print("Welcome to the Password Strength Checker")
    print("Enter 'q' to quit at any time.\n")

    while True:
        pwd = input("Enter a password to test: ").strip()
        if pwd.lower() == "q":
            print("Goodbye! Stay safe online.")
            break

        score = password_strength(pwd)
        print(f"Password strength score: {score}\n")

if __name__ == "__main__":
    main()