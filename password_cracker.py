import itertools
import string
import sys

# ----------------------------
# Helpers
# ----------------------------

def get_input_list(prompt):
    data = input(prompt)
    return [item.strip() for item in data.split(",") if item.strip()]

def get_special_chars():
    choice = input("Use all special characters? (y/n): ").lower()
    if choice == 'y':
        return list(string.punctuation)
    else:
        return get_input_list("Enter special characters (comma-separated): ")

def apply_variations(words):
    variations = set()

    for word in words:
        variations.add(word.lower())
        variations.add(word.upper())
        variations.add(word.capitalize())

    return list(variations) 

def apply_leetspeak(words):
    leet_map = {
        'a': '@',
        'o': '0',
        'e': '3',
        'i': '1',
        's': '$'
    }

    leet_words = set()

    for word in words:
        new_word = word
        for char, repl in leet_map.items():
            new_word = new_word.replace(char, repl)
            new_word = new_word.replace(char.upper(), repl)
        leet_words.add(new_word)

    return list(leet_words)

# ----------------------------
# Main Program
# ----------------------------
def color_text(text, strength):
    if strength == "Strong":
        return f"\033[92m{text}\033[0m"  # Green
    elif strength == "Medium":
        return f"\033[93m{text}\033[0m"  # Yellow
    else:
        return f"\033[91m{text}\033[0m"  # Red

def check_strength(password):
    length = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    score = sum([has_lower, has_upper, has_digit, has_special])

    # Strength logic
    if length >= 12 and score >= 3:
        return "Strong"
    elif length >= 8 and score >= 2:
        return "Medium"
    else:
        return "Weak"
def main():
    structures = {
        1: ["words", "numbers", "special"],
        2: ["words", "special", "numbers"],
        3: ["numbers", "words", "special"],
        4: ["special", "words", "numbers"]
    }

    print("\nChoose structure:")
    print("1. words + numbers + special")
    print("2. words + special + numbers")
    print("3. numbers + words + special")
    print("4. special + words + numbers")

    try:
        choice = int(input("Enter choice (1-4): "))
        structure = structures.get(choice)

        if not structure:
            print("Invalid choice!")
            return

        # Inputs
        words = get_input_list("Enter words (comma-separated): ")
        numbers = get_input_list("Enter numbers (comma-separated): ")
        specials = get_special_chars()

        # Variations
        if input("Apply word variations? (y/n): ").lower() == 'y':
            words = apply_variations(words)

        if input("Apply leetspeak? (y/n): ").lower() == 'y':
            words += apply_leetspeak(words)

        words = list(set(words))  # remove duplicates

        # Limit
        max_limit = int(input("Max passwords to generate (e.g. 10000): "))

        # Save option
        save = input("Save to file? (y/n): ").lower() == 'y'
        file = None
        if save:
            filename = input("Enter filename: ")
            file = open(filename, "w")

        data_map = {
            "words": words,
            "numbers": numbers,
            "special": specials
        }

        total = 1
        for key in structure:
            total *= len(data_map[key])

        print(f"\nTotal possible combinations: {total}")

        if total > max_limit:
            print("⚠️ Limiting output to prevent overload...\n")

        print("Generating...\n")

        count = 0

        for combo in itertools.product(*(data_map[key] for key in structure)):
            password = "".join(combo)
            strength = check_strength(password)

            output = f"{password}  -> {strength}"

            if file:
                file.write(output + "\n")
            else:
                 print(output)

            count += 1

            # Progress indicator
            if count % 1000 == 0:
                print(f"Generated: {count}")

            if count >= max_limit:
                break

        if file:
            file.close()
            print(f"\nSaved to file successfully.")

        print(f"\nDone. Generated {count} passwords.")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit()

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()