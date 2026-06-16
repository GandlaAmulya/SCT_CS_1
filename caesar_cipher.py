print("=" * 45)
print("      CAESAR CIPHER PROGRAM")
print("=" * 45)

print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

result = ""

if choice == "1":
    # Encrypt
    for char in message:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char
        else:
            result += char

    print("\n🔒 Encrypted Message:", result)

elif choice == "2":
    # Decrypt
    for char in message:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            result += new_char
        else:
            result += char

    print("\n🔓 Decrypted Message:", result)

else:
    print("❌ Invalid choice. Please run the program again.")