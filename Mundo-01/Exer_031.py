km_viagem = float(input("Digite quantos Km da viagem: "))

if km_viagem > 200:
    preco_passagem = km_viagem * 0.45
    print(f"Para uma viagem de {km_viagem}Km, você vai pagar R${preco_passagem}")
else:
    preco_passagem = km_viagem * 0.50
    print(f"Para uma viagem de {km_viagem}Km, você vai pagar R${preco_passagem}")
