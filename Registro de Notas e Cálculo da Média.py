notas = []
while True:
    entrada = input("Digite a nota (0-10) ou 'fim' para encerrar: ").lower()
    
    if entrada == 'fim':
        break
    
    try:
        nota = float(entrada)
        if 0 <= nota <= 10:
            notas.append(nota)
        else:
            print("Erro: A nota deve estar entre 0 e 10.")
    except ValueError:
        print("Erro: Entrada inválida. Digite um número ou 'fim'.")

if notas:
    media = sum(notas) / len(notas)
    print(f"\nTotal de notas válidas: {len(notas)}")
    print(f"Média da turma: {media:.2f}")
else:
    print("Nenhuma nota foi registrada.")