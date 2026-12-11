Original file is located at
    https://colab.research.google.com/drive/1T7jx83ifPfKHaVRIuyZ4Bg-_b3noIY9W
"""

phonebook = {}

def add_contact():
    name = input("Enter contact name: ").strip()
    if name in phonebook:
        print(name, "is already in the phone book.")
    else:
        number = input("Enter phone number: ").strip()
        phonebook[name] = number
        print("Contact added:", name, "-", number)

def search_contact():
    name = input("Enter name to search: ").strip()
    if name in phonebook:
        print(name, ":", phonebook[name])
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in phonebook:
        new_number = input("Enter new phone number: ").strip()
        phonebook[name] = new_number
        print("Updated", name, "to", new_number)
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in phonebook:
        del phonebook[name]
        print("Deleted:", name)
    else:
        print("Contact not found.")

while True:
    print("\n--- Phone Book Menu ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Number")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice (1-5): ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting phone book. Total contacts saved:", len(phonebook))
        break
    else:
        print("Invalid choice. Enter a number between 1 and 5.")

---

def analyze_sentence(sentence):
    raw_words = sentence.split()
    clean_words = []

    for w in raw_words:
        cleaned = w.strip(".,!?;:\"'()").lower()
        if cleaned != "":
            clean_words.append(cleaned)

    total_words = len(clean_words)

    longest = ""
    for w in clean_words:
        if len(w) > len(longest):
            longest = w

    freq = {}
    for w in clean_words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1

    return total_words, longest, freq

text = input("Enter a sentence: ")
count, longest_word, word_freq = analyze_sentence(text)

print("\nTotal words:", count)
print("Longest word:", longest_word, "(" + str(len(longest_word)) + " letters)")
print("Word frequency:")
for word, times in word_freq.items():
    print(word, ":", times)
