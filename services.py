from __future__ import annotations

from typing import Optional

from models import Cliente, Conta, ContaCorrente, Deposito, PessoaFisica, Saque


def filtrar_cliente(cpf: str, clientes: list[PessoaFisica]) -> Optional[PessoaFisica]:
    return next((cliente for cliente in clientes if cliente.cpf == cpf), None)


def recuperar_conta_cliente(cliente: Cliente, numero_conta: int | None = None) -> Optional[Conta]:
    if not cliente.contas:
        return None

    if numero_conta is None:
        if len(cliente.contas) == 1:
            return cliente.contas[0]
        return None

    return next((conta for conta in cliente.contas if conta.numero == numero_conta), None)


def criar_cliente(
    clientes: list[PessoaFisica],
    nome: str,
    data_nascimento: str,
    cpf: str,
    endereco: str,
) -> tuple[bool, str]:
    if filtrar_cliente(cpf, clientes):
        return False, "@@@ Já existe cliente com esse CPF. @@@"

    try:
        cliente = PessoaFisica(
            nome=nome,
            data_nascimento=data_nascimento,
            cpf=cpf,
            endereco=endereco,
        )
    except ValueError:
        return False, "@@@ Data de nascimento inválida. Use dd-mm-aaaa. @@@"

    clientes.append(cliente)
    return True, "=== Cliente criado com sucesso. ==="


def criar_conta(
    clientes: list[PessoaFisica],
    contas: list[ContaCorrente],
    cpf: str,
    numero_conta: int,
) -> tuple[bool, str]:
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        return False, "@@@ Cliente não encontrado. Crie o cliente antes da conta. @@@"

    conta = ContaCorrente.nova_conta(cliente=cliente, numero=numero_conta)
    contas.append(conta)
    cliente.adicionar_conta(conta)

    return True, f"=== Conta criada com sucesso. Agência: {conta.agencia} | Conta: {conta.numero} ==="


def listar_contas(contas: list[ContaCorrente]) -> str:
    if not contas:
        return "@@@ Nenhuma conta cadastrada. @@@"

    linhas: list[str] = []

    for conta in contas:
        nome_cliente = getattr(conta.cliente, "nome", "N/A")
        linhas.append(
            "\n".join(
                [
                    f"Agência:\t{conta.agencia}",
                    f"Conta:\t\t{conta.numero}",
                    f"Titular:\t{nome_cliente}",
                    "-" * 40,
                ]
            )
        )

    return "\n".join(linhas)


def processar_deposito(
    clientes: list[PessoaFisica],
    cpf: str,
    valor: float,
    numero_conta: int | None = None,
) -> tuple[bool, str]:
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        return False, "@@@ Cliente não encontrado. @@@"

    conta = recuperar_conta_cliente(cliente, numero_conta)
    if not conta:
        if numero_conta is None and len(cliente.contas) > 1:
            return False, "@@@ Cliente possui múltiplas contas. Informe o número da conta. @@@"
        return False, "@@@ Conta não encontrada. @@@"

    sucesso = cliente.realizar_transacao(conta, Deposito(valor))
    if not sucesso:
        return False, "@@@ Operação falhou: valor inválido. @@@"

    return True, "=== Depósito realizado com sucesso. ==="


def processar_saque(
    clientes: list[PessoaFisica],
    cpf: str,
    valor: float,
    numero_conta: int | None = None,
) -> tuple[bool, str]:
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        return False, "@@@ Cliente não encontrado. @@@"

    conta = recuperar_conta_cliente(cliente, numero_conta)
    if not conta:
        if numero_conta is None and len(cliente.contas) > 1:
            return False, "@@@ Cliente possui múltiplas contas. Informe o número da conta. @@@"
        return False, "@@@ Conta não encontrada. @@@"

    if valor <= 0:
        return False, "@@@ Operação falhou: valor inválido. @@@"

    if isinstance(conta, ContaCorrente):
        numero_saques = sum(
            1
            for transacao in conta.historico.transacoes
            if transacao["tipo"] == "Saque"
        )

        if valor > conta.limite:
            return False, "@@@ Operação falhou: valor excede o limite por saque. @@@"

        if numero_saques >= conta.limite_saques:
            return False, "@@@ Operação falhou: número máximo de saques excedido. @@@"

    if valor > conta.saldo:
        return False, "@@@ Operação falhou: saldo insuficiente. @@@"

    sucesso = cliente.realizar_transacao(conta, Saque(valor))
    if not sucesso:
        return False, "@@@ Operação falhou ao realizar saque. @@@"

    return True, "=== Saque realizado com sucesso. ==="


def gerar_extrato(
    clientes: list[PessoaFisica],
    cpf: str,
    numero_conta: int | None = None,
) -> tuple[bool, str]:
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        return False, "@@@ Cliente não encontrado. @@@"

    conta = recuperar_conta_cliente(cliente, numero_conta)
    if not conta:
        if numero_conta is None and len(cliente.contas) > 1:
            return False, "@@@ Cliente possui múltiplas contas. Informe o número da conta. @@@"
        return False, "@@@ Conta não encontrada. @@@"

    linhas = ["================ EXTRATO ================"]

    if not conta.historico.transacoes:
        linhas.append("Não foram realizadas movimentações.")
    else:
        for transacao in conta.historico.transacoes:
            linhas.append(
                f"{transacao['tipo']}: R$ {float(transacao['valor']):.2f} ({transacao['data']})"
            )

    linhas.append(f"\nSaldo: R$ {conta.saldo:.2f}")
    linhas.append("==========================================")

    return True, "\n".join(linhas)