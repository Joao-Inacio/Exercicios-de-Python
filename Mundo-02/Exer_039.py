from datetime import datetime

ano_atual = datetime.now().year
ano_nascimento = int(input("Digite seu ano de nascimento: "))
idade = ano_atual - ano_nascimento

if idade > 18:
    print(f"Você tem {idade}. Você deveria ter se alistado a {idade - 18} anos atrás")
elif idade < 18:
    print(f"Você tem {idade}. Você dever se alista daqui a {18 - idade} anos")
else:
    print(f"Você tem {idade}. Você dever se alista esse anos")
