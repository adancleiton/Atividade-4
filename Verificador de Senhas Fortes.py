while True:
    senha = input("\nDigite uma senha (ou 'sair'): ")
    
    if senha.lower() == 'sair':
        break
        
    tem_oito_char = len(senha) >= 8
    tem_numero = any(char.isdigit() for char in senha)
    
    if tem_oito_char and tem_numero:
        print("Senha Forte! Cadastro realizado.")
        break
    else:
        print("Senha Fraca:")
        if not tem_oito_char: print("- Mínimo de 8 caracteres.")
        if not tem_numero: print("- Deve conter pelo menos um número.")