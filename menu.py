from __future__ import annotations

from textwrap import dedent

from models import ContaCorrente, PessoaFisica
from services import (
    criar_cliente,
    criar_conta,
    gerar_extrato,
    listar_contas,
    processar_deposito,
    processar_saque,
)


def exibir_menu() -> str:
    return input(
        dedent(
            """
            ================ MENU ================
            [nu] Novo usuário
            [nc] Nova conta
            [lc] Listar contas
            [d]  Depositar
            [s]  Sacar
            [e]  Extrato
            [q]  Sair
            => """
        )
    ).strip().lower()


def ler_numero_conta_opcional() -> int | None:
    entrada = input(
        "Informe o número da conta "
        "(pressione Enter se o cliente tiver apenas uma conta): "
    ).strip()

    if not entrada:
        return None

    try:
        return int(entrada)
    except ValueError:
        print("\n@@@ Número de conta inválido. @@@")
        return None


def menu_criar_cliente(clientes: list[PessoaFisica]) -> None:
    print("\n=== Cadastro de cliente ===")
    cpf = input("Informe o CPF (somente números): ").strip()
    nome = input("Informe o nome completo: ").strip()
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ").strip()
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/UF): ").strip()

    sucesso, mensagem = criar_cliente(
        clientes=clientes,
        nome=nome,
        data_nascimento=data_nascimento,
        cpf=cpf,
        endereco=endereco,
    )
    print(f"\n{mensagem}")


def menu_criar_conta(clientes: list[PessoaFisica], contas: list[ContaCorrente]) -> None:
    print("\n=== Criação de conta ===")
    cpf = input("Informe o CPF do cliente: ").strip()

    sucesso, mensagem = criar_conta(
        clientes=clientes,
        contas=contas,
        cpf=cpf,
        numero_conta=len(contas) + 1,
    )
    print(f"\n{mensagem}")


def menu_listar_contas(contas: list[ContaCorrente]) -> None:
    print("\n=== Lista de contas ===")
    print(listar_contas(contas))


def menu_depositar(clientes: list[PessoaFisica]) -> None:
    print("\n=== Depósito ===")
    cpf = input("Informe o CPF do cliente: ").strip()

    numero_conta = ler_numero_conta_opcional()
    if numero_conta is None:
        confirmacao = input(
            "Deseja continuar sem informar conta específica? [s/n]: "
        ).strip().lower()
        if confirmacao != "s":
            print("\n@@@ Operação cancelada. @@@")
            return

    try:
        valor = float(input("Informe o valor do depósito: "))
    except ValueError:
        print("\n@@@ Valor inválido. @@@")
        return

    sucesso, mensagem = processar_deposito(
        clientes=clientes,
        cpf=cpf,
        valor=valor,
        numero_conta=numero_conta,
    )
    print(f"\n{mensagem}")


def menu_sacar(clientes: list[PessoaFisica]) -> None:
    print("\n=== Saque ===")
    cpf = input("Informe o CPF do cliente: ").strip()

    numero_conta = ler_numero_conta_opcional()
    if numero_conta is None:
        confirmacao = input(
            "Deseja continuar sem informar conta específica? [s/n]: "
        ).strip().lower()
        if confirmacao != "s":
            print("\n@@@ Operação cancelada. @@@")
            return

    try:
        valor = float(input("Informe o valor do saque: "))
    except ValueError:
        print("\n@@@ Valor inválido. @@@")
        return

    sucesso, mensagem = processar_saque(
        clientes=clientes,
        cpf=cpf,
        valor=valor,
        numero_conta=numero_conta,
    )
    print(f"\n{mensagem}")


def menu_extrato(clientes: list[PessoaFisica]) -> None:
    print("\n=== Extrato ===")
    cpf = input("Informe o CPF do cliente: ").strip()

    numero_conta = ler_numero_conta_opcional()
    if numero_conta is None:
        confirmacao = input(
            "Deseja continuar sem informar conta específica? [s/n]: "
        ).strip().lower()
        if confirmacao != "s":
            print("\n@@@ Operação cancelada. @@@")
            return

    sucesso, mensagem = gerar_extrato(
        clientes=clientes,
        cpf=cpf,
        numero_conta=numero_conta,
    )
    print(f"\n{mensagem}")