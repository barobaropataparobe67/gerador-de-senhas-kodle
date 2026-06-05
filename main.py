import random
elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
tds = int(input("Quantos caracteres tera a senha? "))

senha = ""

for i in range(tds):
    senha += random.choice(elements)

print("A sua senha:", senha)
