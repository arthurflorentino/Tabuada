# função
def tabuada(n):
    print(f"Tabuada do {n}: ")
    for i in range(0, 11):
        print(f"{n} x {i} = {n * i}")

# main
numero = int(input("Digite um número: "))
tabuada(numero)