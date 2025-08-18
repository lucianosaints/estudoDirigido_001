idade= int(input("qual sua idade ?:"))

if idade >= 60:
    print("voce é idoso.")
elif idade >18:
    print("voce é adulto.")
else:
    print("voce é menor de idade.")
print("qual a sua cidade ? : ")

cidade = input("Qual a sua cidade?: ")
print(f"Sua idade é {idade} anos e você mora em {cidade}.")