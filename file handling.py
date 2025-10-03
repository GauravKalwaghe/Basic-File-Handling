def find_and_replace(filename, old_word, new_word):
    try:
        # Step 1: Open file and read contents
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        # Step 2: Replace occurrences
        if old_word not in content:
            print(f"⚠️ Word '{old_word}' not found in file.")
        else:
            content = content.replace(old_word, new_word)
            print(f"✅ Replaced all occurrences of '{old_word}' with '{new_word}'.")

        # Step 3: Save modified content back to file
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: Permission denied to read/write '{filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Example
if __name__ == "__main__":
    filename = "test.txt"  
    old_word = input("Enter the word you want to replace: ")
    new_word = input("Enter the new word: ")
    find_and_replace(filename, old_word, new_word)
