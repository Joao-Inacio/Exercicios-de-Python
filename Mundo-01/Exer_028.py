from random import randint

numero_usuario = int(input("Pense um número: "))
numero_pc = randint(0, 5)

if numero_usuario == numero_pc:
    print(f"Parabéns, você acertou o número {numero_pc} que o pc pensou")
else:
    print(
        f"Você perdeu, o pc pensou no número {numero_pc} e você pensou no número {numero_usuario}"
    )
