km = int(input("Digite a velocidade: "))
velocidade_maxima = 80
if km > velocidade_maxima:
    multa = (km - velocidade_maxima) * 7
    print(f"Você foi multado, a multa vai custa R${multa}")
else:
    print("Tudo normal, dirija com segurança")
