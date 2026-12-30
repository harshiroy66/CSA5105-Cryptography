
def affine_decrypt(cipher, a, b):
    result = ""

    inverse = 0

    for i in range(26):
        if (a * i) % 26 == 1:
            inverse = i
            break

    for ch in cipher.upper():
        if ch.isalpha():
            c = ord(ch) - 65
            p = (inverse * (c - b)) % 26
            result += chr(p + 65)
        else:
            result += ch

    return result


cipher = input("Enter ciphertext: ")

a = 3
b = 15

print("Key: a =", a, "b =", b)
print("Decrypted text:", affine_decrypt(cipher, a, b))
