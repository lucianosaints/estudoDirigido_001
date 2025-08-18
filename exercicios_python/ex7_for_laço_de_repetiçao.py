#numero=int(input("Digite um numero para ver a tabuada:"))
#for i in range(1,11):
    #print(f"{numero}x{i}={numero * i }")

for numero in range(1, 11): 
    print(f"tabuada de 1 a 10 {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
