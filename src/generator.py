import random
import string
import math

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    pwd = "".join(random.choice(chars) for _ in range(length))
    entropy = length * math.log2(len(chars))
    return pwd, entropy

def main():
    pwd, ent = generate_password(16)
    print("Generated Password:", pwd)
    print(f"Entropy: {ent:.2f} bits of security")

if __name__ == "__main__":
    main()
