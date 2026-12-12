reta1 = float(input("Primeiro Segmentos: "))
reta2 = float(input("Segundo Segmentos: "))
reta3 = float(input("Terceiro Segmentos: "))
if reta1 < reta2 + reta3 and reta2 < reta1 + reta3 and reta3 < reta1 + reta2:
    print("O Seguimento acima PODEM FORMA um Triangulo")
else:
    print("O Seguimento acima NÂO PODEM FORMA um Triangulo")
