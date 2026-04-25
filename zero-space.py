import pyperclip

print("en/de\n")
code = input()
print("type text\n")
ans = input()

def encode(text):
    utf = text.encode("utf-8")
    bits = ''.join(format(byte, '08b') for byte in utf)

    print(bits)

    zeroSpace = bits.replace("0","​").replace("1","‌")

    pyperclip.copy(zeroSpace)

def decode(space):
    bits = space.replace("​","0").replace("‌","1")
    
    bytes_list = [bits[i:i+8] for i in range(0, len(bits), 8)]
    byte_values = [int(b, 2) for b in bytes_list]
    b = bytes(byte_values)
    text = b.decode("utf-8")

    print(text)
    pyperclip.copy(text)

if code == "de":
    decode(ans)
else:
    encode(ans)
