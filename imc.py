from database import criar_tabela, salvar, listar

def calcular_imc(peso, altura):
    return peso / (altura * altura)

def classificar(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"

criar_tabela()
1
while True:
    print("\n=== SISTEMA DE IMC ===")
    print("1 - Calcular IMC")
    print("2 - Ver registros salvos")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do paciente: ")
        peso = float(input("Peso (kg): "))
        altura = float(input("Altura (m): "))

        imc = calcular_imc(peso, altura)
        classificacao = classificar(imc)

        print(f"\nIMC: {imc:.2f}")
        print(f"Classificação: {classificacao}")

        salvar(nome, peso, altura, imc, classificacao)
        print("Paciente salvo!")

    elif opcao == "2":
        dados = listar()
        print("\n=== PACIENTES CADASTRADOS ===")
        for p in dados:
            print(f"ID: {p[0]} | Nome: {p[1]} | IMC: {p[4]:.2f} | {p[5]}")

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
