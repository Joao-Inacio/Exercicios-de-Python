numero = int(input("Digite um número: "))
opcao = int(
    input(
        "Qual será a base de conversão: 1 para binário, 2 para octal e 3 para hexadecimal."
    )
)
if opcao == 1:
    print(f"O número {numero} em binário é: {bin(numero)}")
elif opcao == 2:
    print(f"O número {numero} em octal é: {oct(numero)}")
elif opcao == 3:
    print(f"O número {numero} em hexadecimal é: {hex(numero)}")
else:
    print(f"Opção {opcao} invalida")
