# Calculadora simples

while True:
    # Recebendo os números do usuário
    num1 = input("Digite o primeiro número: ")
    num2 = input("Digite o segundo número: ")

    # Convertendo para float
    num1 = float(num1)
    num2 = float(num2)

    # Escolha da operação
    print("\nEscolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Digite a opção (1/2/3/4): ")

    # Condicional para executar a operação
    if opcao == "1":
        resultado = num1 + num2
        print("Resultado:", resultado)

    elif opcao == "2":
        resultado = num1 - num2
        print("Resultado:", resultado)

    elif opcao == "3":
        resultado = num1 * num2
        print("Resultado:", resultado)

    elif opcao == "4":
        if num2 != 0:
            resultado = num1 / num2
            print("Resultado:", resultado)
        else:
            print("Erro: divisão por zero!")

    else:
        print("Opção inválida!")

    # Perguntar se o usuário quer continuar
    continuar = input("\nDeseja fazer outra operação? (s/n): ").lower()
    if continuar != "s":
        print("Encerrando a calculadora...")
        break