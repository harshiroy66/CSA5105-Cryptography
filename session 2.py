
text = input("Enter plaintext: ").upper()
key = input("Enter 26-letter substitution key: ").upper()

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

if len(key) != 26 or len(set(key)) != 26 or not key.isalpha():
    print("Invalid key")
else:
    result = ""

    for ch in text:
        if ch in alphabet:
            result += key[alphabet.index(ch)]
        else:
            result += ch

    print("Encrypted text:", result)
