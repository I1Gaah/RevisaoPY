from ler import ler
import datetime as dt

def menu():
    dados = ler()
    raca = list(dados.keys())
    peso = list(dados.values())  # valores do dicionário

    while True:  # ← loop principal do menu
        print(f"BEM-VINDO AO PET ---- {dt.datetime.now().strftime('%d/%m %H:%M')}")
        for i in range(len(raca)):
            print(f"Escolha a raça \n {i+1} --- {raca[i]}")

        opcao = input("Digite a raça desejada: ")
        match opcao:
            case "1":
                print(f"{raca[0]} -- R${peso[0] * 2}")
                continue  # ← volta pro while
            case "2":
                print(f"{raca[1]} -- R${peso[1] * 2}")
                continue
            case "0":
                print("Saindo...")
                break    # ← sai do while

menu()