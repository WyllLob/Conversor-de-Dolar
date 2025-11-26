print("=== CONVERSOR DE DÓLAR PARA REAL ===")

def menu():
    print("""
    [0] SAIR
    [1] REAL → DÓLAR
    [2] DÓLAR → REAL
    """)
    return input("Escolha uma opção: ")


def converter_real(valor, cotacao):
    return valor / cotacao


def converter_dolar(valor, cotacao):
    return valor * cotacao


def main():
    dolar = 5.3835  

    while True:
        opcao = menu()

        if opcao == "1":
            valor = float(input("Insira o valor em REAL: "))
            resultado = converter_real(valor, dolar)
            print(f"Valor convertido: US$ {resultado:.2f}\n")

        elif opcao == "2":
            valor = float(input("Insira o valor em DÓLAR: "))
            resultado = converter_dolar(valor, dolar)
            print(f"Valor convertido: R$ {resultado:.2f}\n")

        elif opcao == "0":
            print("=== Saindo... Obrigado por usar o sistema! ===")
            break

        else:
            print("Opção inválida! Tente novamente.\n")


main()