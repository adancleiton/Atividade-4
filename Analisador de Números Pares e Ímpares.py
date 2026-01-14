pares = 0
impares = 0

while True:
    entrada = input("Digite um número inteiro ou 'fim' para ver o resumo: ").lower()
    
    if entrada == 'fim':
        break
    
    try:
        num = int(entrada)
        if num % 2 == 0:
            print(f"{num} é PAR.")
            pares += 1
        else:
            print(f"{num} é ÍMPAR.")
            impares += 1
    except ValueError:
        print("Erro: Por favor, insira um número inteiro válido.")

print("\n--- Resultado Final ---")
print(f"Total de Pares: {pares}")
print(f"Total de Ímpares: {impares}")