valor_casa = float(input("Qual o valor da casa? R$"))
salario = float(input("Qual o valor do seu Salário? R$"))
parcelas_anos = int(input("E quantos anos pretende parcela? "))
meses = parcelas_anos * 12
if (valor_casa / meses) < ((30 / 100) * salario):
    print(
        f"Para pagar uma case de R${valor_casa} em {parcelas_anos} anos as prestações será de R${valor_casa / meses:.2f}. Empréstimo pode SER CONCEDIDO "
    )
else:
    print(
        f"Para pagar uma case de R${valor_casa} em {parcelas_anos} anos as prestações será de R${valor_casa / meses:.2f}. Empréstimo NÂO pode SER CONCEDIDO "
    )
