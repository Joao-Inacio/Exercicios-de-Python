nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media < 5:
    print(f"Sua Média foi de {media}, e sua situação: REPROVADO")
elif media > 5 and media < 6.9:
    print(f"Sua Média foi de {media}, e sua situação: RECUPERAÇÃO")
else:
    print(f"Sua Média foi de {media}, e sua situação: APROVADO. PARABÉNS")
