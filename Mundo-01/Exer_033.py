n1 = int(input("Primeiro valor: "))
n2 = int(input("Segundo valor: "))
n3 = int(input("Terceiro valor: "))
mair_valor = n1
menor_valor = n1
if n2 > n1 and n2 > n3:
    mair_valor = n2
if n3 > n1 and n3 > n2:
    mair_valor = n3
if n2 < n1 and n2 < n3:
    menor_valor = n2
if n3 < n1 and n3 < n1:
    menor_valor = n3

print(f"O Menor número é {menor_valor}")
print(f"O Maior número é {mair_valor}")
