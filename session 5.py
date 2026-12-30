
def affine_encrypt(text, a, b):
    result = ""

    for ch in text.upper():
        if ch.isalpha():
            p = ord(ch) - ord('A')
            c = (a * p + b) % 26
            result += chr(c + ord('A'))
        else:
            result += ch

    return result


text = input("Enter plaintext: ")
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

if a % 2 == 0 or a % 13 == 0:
    print("Invalid value of a. Choose a coprime with 26.")
else:
    encrypted = affine_encrypt(text, a, b)
    print("Encrypted text:", encrypted)
