nome_do_usuario = "adrialysson"

senha_correta = "1234"
 
tentativas = 3
 
while tentativas > 0:

    usuario = input("Digite o nome de usuário: ")

    senha = input("Digite a senha: ")
 
    if usuario == nome_do_usuario and senha == senha_correta:

        print("\nAcesso permitido! Bem-vindo ao sistema.")

        break

    else:

        tentativas -= 1

        print(f"\nUsuário ou senha incorretos. Tentativas restantes: {tentativas}")
 
    if tentativas == 0:

            print("\nNúmero máximo de tentativas excedido. Acesso bloqueado.")
 
print('vamos fazer uma verificaçâo de idade! ')

idade = int(input("Digite sua idade: "))
 
if idade >= 12:

    print("Você pode assistir ao filme.")

else:

    print("Você não pode assistir ao filme.")
 
print('agoa vamos verificar se um numero e positivo , negativo ou neutro!')

numero = float(input("Digite um número: "))
 
if numero > 0:

    print("Número positivo")

elif numero == 0:

    print("Número neutro")

else:

    print("Número negativo")
 
nota = float(input('digite uma nota entre 0 e 10'))
 
while nota < 0 or nota > 10:

  print('valor inválido! A nota deve estar entre 0 e 10. ')

  nota = float(input('digite novamente:'))

  print(f'nota válida; {nota}')
 
nome = input("Digite seu nome: ")

while len(nome) <= 3:

    print("O nome deve ter mais que 3 caracteres.")

    nome = input("Digite seu nome novamente: ")
 
 
idade = int(input("Digite sua idade: "))

while idade < 0 or idade > 150:

    print("Idade inválida! Deve estar entre 0 e 150.")

    idade = int(input("Digite sua idade novamente: "))
 
 
salario = float(input("Digite seu salário: "))

while salario < 0:

    print("O salário não pode ser negativo.")

    salario = float(input("Digite seu salário novamente: "))
 
print("\n Dados válidos:")

print(f"Nome: {nome}")

print(f"Idade: {idade}")

print(f"Salário: R$ {salario:.2f}")
 
frase = input("Digite uma frase: ")
 
 
if frase.replace(" ", "").isalpha():

    nova_frase = frase.swapcase()  

    print("Frase com letras invertidas:", nova_frase)

else:

    print("A frase deve conter apenas letras (sem números ou símbolos).")
 
frase = input("Digite uma frase: ")
 
if frase.lower().startswith("olá") and frase.endswith("?"):

    print(" A frase começa com 'olá' e termina com '?'.")

else:

    print(" A frase não atende aos dois critérios.")
 
frase = input("Digite uma frase: ")

palavra_anterior = input("Digite a palavra que deseja substituir: ")

palavra_substituta = input("Digite a nova palavra: ")
 
 
nova_frase = frase.replace(palavra_anterior, palavra_substituta)
 
print("Frase atualizada:")

print(frase_atualizada)
 
