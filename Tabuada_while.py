# função
def tabuada(n):
    i = 1
    print(f"Tabuada do {n}:")
    while i <= 10:
        print(f"{n} x {i} = {n * i}")
        i += 1

# main
numero = int(input("Digite um número: "))
tabuada(numero)