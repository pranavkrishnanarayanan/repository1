def check_reversible(word):
    # If nothing entered
    if not word:
        print("nothing was input so it can not be reversed")
        return

    # Keep only alphabetical characters
    cleaned = ''.join(char for char in word if char.isalpha())

    # If no alphabets remain
    if not cleaned:
        print("only alphabetical characters accepted")
        return

    # Check reversibility (case-insensitive)
    lower_cleaned = cleaned.lower()
    if lower_cleaned == lower_cleaned[::-1]:
        print("word is reversible")
    else:
        print("this word is not reversible")


# Example usage:
user_input = input("Enter a word: ").strip()
check_reversible(user_input)