# Definindo o nome do aluno que está armazenado no programa
nome_armazenado = "João pedro"

# Definindo o número máximo de tentativas
tentativas_max = 6
tentativa = 1

# Função para montar o nome letra por letra
def montar_nome_letra_por_letra():
    nome_montado = ""
    print(f"Dica: O nome tem {len(nome_armazenado)} caracteres.")
    for i in range(len(nome_armazenado)):
        letra = input(f"Digite a {i+1}ª letra do nome: ")
        nome_montado += letra
    return nome_montado

# Pergunta ao usuário o modo de entrada
print("Escolha o modo de entrada:")
print("1 - Digitar o nome completo")
print("2 - Montar o nome letra por letra")
modo = input("Digite 1 ou 2: ")

# Loop para permitir até 6 tentativas
while tentativa <= tentativas_max:
    # Verifica o modo escolhido
    if modo == "1":
        # Modo 1: Digitar o nome completo
        nome_digitado = input(f"Tentativa {tentativa} de {tentativas_max} - Digite o nome do aluno: ")
    elif modo == "2":
        # Modo 2: Montar letra por letra
        print(f"Tentativa {tentativa} de {tentativas_max} - Monte o nome letra por letra:")
        nome_digitado = montar_nome_letra_por_letra()
    else:
        print("Modo inválido! Usando modo padrão (digitar nome completo).")
        nome_digitado = input(f"Tentativa {tentativa} de {tentativas_max} - Digite o nome do aluno: ")

    # Verificando se o nome digitado é igual ao nome armazenado
    if nome_digitado == nome_armazenado:
        print("Parabéns! O nome digitado é igual ao nome armazenado!")
        break  # Sai do loop se o nome estiver correto
    else:
        print("O nome digitado é diferente do nome armazenado.")
        tentativa += 1  # Incrementa a tentativa
    
    # Verifica se atingiu o limite de tentativas
    if tentativa > tentativas_max:
        print("Você esgotou todas as tentativas. O nome correto era:", nome_armazenado)