#def saudacao(nome):
    #return f"olá,{nome}!"
#usuario=input("Digite seu nome:")
#print(saudacao(usuario))

def saudacao(nome):
    return f"olá, {nome}!"

def idade_para_100(idade):
    return 100 - idade

usuario = input("Digite seu nome: ")
print(saudacao(usuario))

idade = int(input("Digite sua idade: "))
print(f"Faltam {idade_para_100(idade)} anos para você completar 100 anos.")

