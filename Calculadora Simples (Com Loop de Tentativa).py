while True:
    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        op = input("Operação (+, -, *, /): ")

        if op == '+':
            res = n1 + n2
        elif op == '-':
            res = n1 - n2
        elif op == '*':
            res = n1 * n2
        elif op == '/':
            if n2 == 0:
                print("Erro: Divisão por zero não permitida!")
                continue
            res = n1 / n2
        else:
            print("Operação inválida! Tente novamente.")
            continue

        print(f"Resultado: {res}")
        break  # Sai do loop após o sucesso
    except ValueError:
        print("Erro: Por favor, digite apenas números.")