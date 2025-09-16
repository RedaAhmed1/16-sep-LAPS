text = input("Enter some text: ")
shift_val = int(input("Enter the key (1-25): "))
shift_val = shift_val % 26  
encrypted_text = ""

for char in text:
    if char.isalpha():
        if char.isupper():
            base = ord('A')
        else:
            base = ord('a')
        new_char = chr((ord(char) - base + shift_val)%26 + base)
        encrypted_text += new_char
    else:
        encrypted_text += char
print("Encrypted text:", encrypted_text)
        