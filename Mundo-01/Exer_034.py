salario = float(input("Digite o seu salário: R$"))

if salario > 1250:
    novo_salario = ((10 / 100) * salario) + salario
    print(f"Para quem ganhava R${salario}. Seu novo salário R${novo_salario}")
else:
    novo_salario = ((15 / 100) * salario) + salario
    print(f"Para quem ganhava R${salario}. Seu novo salário R${novo_salario}")
