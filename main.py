from __future__ import annotations

from models import ContaCorrente, PessoaFisica
from menu import (
    exibir_menu,
    menu_criar_cliente,
    menu_criar_conta,
    menu_listar_contas,
    menu_depositar,
    menu_sacar,
    menu_extrato,
)


def main() -> None:
    clientes: list[PessoaFisica] = []
    contas: list[ContaCorrente] = []

    while True:
        opcao = exibir_menu()

        if opcao == "nu":
            menu_criar_cliente(clientes)

        elif opcao == "nc":
            menu_criar_conta(clientes, contas)

        elif opcao == "lc":
            menu_listar_contas(contas)

        elif opcao == "d":
            menu_depositar(clientes)

        elif opcao == "s":
            menu_sacar(clientes)

        elif opcao == "e":
            menu_extrato(clientes)

        elif opcao == "q":
            print("\n=== Encerrando sistema. Obrigado! ===")
            break

        else:
            print("\n@@@ Operação inválida, por favor selecione novamente. @@@")


if __name__ == "__main__":
    main()