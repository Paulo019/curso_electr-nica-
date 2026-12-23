from datetime import date

from oficina import Oficina
from cliente import Cliente
from tecnico import Tecnico
from televisao import Televisao
from radio import Radio
from computador import Computador
from reparacao import Reparacao


def ler_numero_positivo(mensagem: str, inteiro: bool = False):
    while True:
        try:
            valor = int(input(mensagem)) if inteiro else float(input(mensagem))
            if valor <= 0:
                print("Introduza um valor superior a zero.")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Tente novamente.")


def main():
    oficina = Oficina()

    tecnicos = [
        Tecnico("Carlos António", "923111222", "Electrónica", "Avançado"),
        Tecnico("Pedro Miguel", "924333444", "Informática", "Intermédio"),
        Tecnico("José Manuel", "925555666", "Telecomunicações", "Avançado")
    ]

    print("\n======================================")
    print("          ELECTROTECH, LDA")
    print("======================================")
    print(oficina.exibir_dados())

    print("\n========== CADASTRO DO CLIENTE ==========")
    cliente = Cliente(
        input("Nome do cliente: "),
        input("Telefone: "),
        input("Email: "),
        input("Endereço: ")
    )

    print("\n========== TIPO DE EQUIPAMENTO ==========")
    print("1 - Televisão\n2 - Rádio\n3 - Computador")
    opcao = input("O que pretende reparar? ").strip()

    if opcao not in ("1", "2", "3"):
        print("Opção inválida. O registo foi cancelado.")
        return

    print("\n========== DADOS DO EQUIPAMENTO ==========")
    marca = input("Marca: ")
    modelo = input("Modelo: ")

    if opcao == "1":
        equipamento = Televisao(
            marca, modelo, input("Tipo de ecrã: "),
            ler_numero_positivo("Polegadas: ")
        )
    elif opcao == "2":
        equipamento = Radio(
            marca, modelo, input("Frequência: "),
            input("Tipo de rádio: ")
        )
    else:
        equipamento = Computador(
            marca, modelo, input("Processador: "),
            ler_numero_positivo("Memória RAM (GB): ", inteiro=True),
            input("Sistema operativo: ")
        )

    print("\n========== TÉCNICOS REGISTADOS ==========")
    for indice, tecnico_registado in enumerate(tecnicos, start=1):
        print(f"{indice} - {tecnico_registado.get_nome()} "
              f"({tecnico_registado.get_especialidade()})")

    while True:
        escolha = input("Escolha o técnico responsável: ").strip()
        if escolha.isdigit() and 1 <= int(escolha) <= len(tecnicos):
            tecnico = tecnicos[int(escolha) - 1]
            break
        print("Opção de técnico inválida.")

    print("\n========== DADOS DA REPARAÇÃO ==========")
    avaria = input("Descrição da avaria: ")
    diagnostico = input("Diagnóstico: ")
    custo = ler_numero_positivo("Custo da reparação (Kz): ")

    reparacao = Reparacao(
        cliente, tecnico, equipamento, date.today().strftime("%d/%m/%Y"),
        avaria, diagnostico, custo
    )

    print("\nREPARAÇÃO REGISTADA COM SUCESSO!")
    reparacao.exibir_relatorio(oficina)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError) as erro:
        print(f"Não foi possível concluir o registo: {erro}")
