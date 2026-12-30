
text = input("Enter plaintext: ")
k = int(input("Enter key (1-25): "))

result = ""

if k < 1 or k > 25:
    print("Invalid key")
else:
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - 65 + k) % 26 + 65)
        elif ch.islower():
            result += chr((ord(ch) - 97 + k) % 26 + 97)
        else:
            result += ch

    print("Encrypted text:", result)
