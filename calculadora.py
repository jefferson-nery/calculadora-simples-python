def adicionar(x, y):
    """Função para adição"""
    return x + y

def subtrair(x, y):
    """Função para subtração"""
    return x - y

def multiplicar(x, y):
    """Função para multiplicação"""
    return x * y

def dividir(x, y):
    """Função para divisão"""
    if y == 0:
        # Previne erro de divisão por zero
        return "Erro! Divisão por zero."
    return x / y

print("Selecione a operação:")
print("1. Adicionar")
print("2. Subtrair")
print("3. Multiplicar")
print("4. Dividir")

while True:
    # Recebe a escolha do usuário
    escolha = input("Digite sua escolha (1/2/3/4): ")

    if escolha in ('1', '2', '3', '4'):
        try:
            # Tenta converter a entrada para número
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")
            continue

        if escolha == '1':
            print(f"{num1} + {num2} = {adicionar(num1, num2)}")

        elif escolha == '2':
            print(f"{num1} - {num2} = {subtrair(num1, num2)}")

        elif escolha == '3':
            print(f"{num1} * {num2} = {multiplicar(num1, num2)}")

        elif escolha == '4':
            print(f"{num1} / {num2} = {dividir(num1, num2)}")
        
        # Pergunta se o usuário quer continuar
        proximo_calculo = input("Quer fazer outro cálculo? (sim/não): ")
        if proximo_calculo.lower() != "sim":
            break
    else:
        print("Entrada inválida.")