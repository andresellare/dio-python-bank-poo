from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime, date


class Historico:
    def __init__(self) -> None:
        self._transacoes: list[dict[str, str | float]] = []

    @property
    def transacoes(self) -> list[dict[str, str | float]]:
        return self._transacoes

    def adicionar_transacao(self, transacao: "Transacao") -> None:
        self._transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            }
        )


class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self) -> float:
        pass

    @abstractmethod
    def registrar(self, conta: "Conta") -> bool:
        pass


class Deposito(Transacao):
    def __init__(self, valor: float) -> None:
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: "Conta") -> bool:
        sucesso = conta.depositar(self.valor)
        if sucesso:
            conta.historico.adicionar_transacao(self)
        return sucesso


class Saque(Transacao):
    def __init__(self, valor: float) -> None:
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: "Conta") -> bool:
        sucesso = conta.sacar(self.valor)
        if sucesso:
            conta.historico.adicionar_transacao(self)
        return sucesso


class Cliente:
    def __init__(self, endereco: str) -> None:
        self.endereco = endereco
        self.contas: list[Conta] = []

    def realizar_transacao(self, conta: "Conta", transacao: Transacao) -> bool:
        return transacao.registrar(conta)

    def adicionar_conta(self, conta: "Conta") -> None:
        self.contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(
        self,
        nome: str,
        data_nascimento: str,
        cpf: str,
        endereco: str,
    ) -> None:
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = self._parse_data(data_nascimento)
        self.cpf = cpf

    @staticmethod
    def _parse_data(data_str: str) -> date:
        return datetime.strptime(data_str, "%d-%m-%Y").date()


class Conta:
    AGENCIA_PADRAO = "0001"

    def __init__(self, numero: int, cliente: Cliente) -> None:
        self._saldo = 0.0
        self._numero = numero
        self._agencia = self.AGENCIA_PADRAO
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> "Conta":
        return cls(numero, cliente)

    @property
    def saldo(self) -> float:
        return self._saldo

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def agencia(self) -> str:
        return self._agencia

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def historico(self) -> Historico:
        return self._historico

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            return False

        if valor > self.saldo:
            return False

        self._saldo -= valor
        return True

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            return False

        self._saldo += valor
        return True


class ContaCorrente(Conta):
    def __init__(
        self,
        numero: int,
        cliente: Cliente,
        limite: float = 500.0,
        limite_saques: int = 3,
    ) -> None:
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> "ContaCorrente":
        return cls(numero, cliente)

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            return False

        if valor > self.limite:
            return False

        numero_saques = sum(
            1
            for transacao in self.historico.transacoes
            if transacao["tipo"] == "Saque"
        )

        if numero_saques >= self.limite_saques:
            return False

        return super().sacar(valor)