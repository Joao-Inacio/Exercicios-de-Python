from datetime import datetime

ano_atual = datetime.now().year


data_nascimento = int(input("Digite seu ano de nascimento: "))
idade = ano_atual - data_nascimento
if idade <= 9:
    print(f"Você tem {idade} anos, e sua categoria é: MIRIM ")
elif idade <= 14:
    print(f"Você tem {idade} anos, e sua categoria é: INFANTIL ")
elif idade <= 19:
    print(f"Você tem {idade} anos, e sua categoria é: JÚNIOR ")
elif idade <= 25:
    print(f"Você tem {idade} anos, e sua categoria é: SÊNIOR ")
else:
    print(f"Você tem {idade} anos, e sua categoria é: MASTER ")
