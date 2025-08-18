#senha_correta="python123"
#tentativa = ""
#while tentativa !=senha_correta:
    #tentativa=input("digite a senha:")
    #print("acesso liberador")

senha_correta = "python123"
tentativas = 0
limite = 3

while tentativas < limite:
    tentativa = input("Digite a senha: ")
    if tentativa == senha_correta:
        print("Acesso liberado")
        break
    else:
        tentativas += 1
        print(f"Senha incorreta! Tentativas restantes: {limite - tentativas}")

if tentativas == limite:
    print("Acesso bloqueado")

