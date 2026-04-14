# Sistema Bancário em Python (POO)

Implementação do desafio da DIO para refatoração de um sistema bancário utilizando **Programação Orientada a Objetos**, seguindo o diagrama UML proposto e aplicando boas práticas de arquitetura.

---

## Objetivo

Evoluir uma versão procedural de um sistema bancário para uma abordagem orientada a objetos, garantindo:

- Separação de responsabilidades
- Reutilização de código
- Organização e escalabilidade
- Clareza de regras de negócio

---

## Arquitetura do Projeto


.
├── main.py # Ponto de entrada da aplicação
├── models.py # Camada de domínio (entidades e regras centrais)
├── services.py # Casos de uso e lógica de aplicação
├── menu.py # Interface de interação via terminal
└── README.md


### Separação de camadas

| Camada     | Responsabilidade |
|------------|----------------|
| `models`   | Entidades e regras de negócio |
| `services` | Orquestração das operações |
| `menu`     | Entrada e saída (interface) |
| `main`     | Fluxo principal da aplicação |

---

## Conceitos aplicados

- Programação Orientada a Objetos (POO)
- Herança (`Conta` → `ContaCorrente`)
- Polimorfismo (`Transacao`, `Deposito`, `Saque`)
- Encapsulamento (`property`, atributos protegidos)
- Classes abstratas (`abc`, `@abstractmethod`)
- Composição (`Conta` → `Historico`)
- Separação de responsabilidades

---

## Funcionalidades

- ✅ Cadastro de cliente (`PessoaFisica`)
- ✅ Criação de conta corrente
- ✅ Depósito
- ✅ Saque com regras:
  - limite por operação
  - limite de quantidade de saques
- ✅ Extrato com histórico de transações
- ✅ Listagem de contas

---

## Como executar

```bash
python main.py
Exemplo de uso
[nu] Novo usuário
[nc] Nova conta
[d]  Depositar
[s]  Sacar
[e]  Extrato
🔍 Decisões de design
1. Uso de classes abstratas

A classe Transacao define um contrato para operações financeiras, garantindo consistência entre diferentes tipos de transação.

2. Separação entre domínio e interface
models.py não possui print()
Interface isolada em menu.py

Isso facilita evolução para:

API (FastAPI)
interface web
testes automatizados
3. Uso de services

A camada services.py centraliza regras de aplicação, evitando acoplamento direto com a interface.

- Limitações atuais
Dados armazenados apenas em memória
Sem persistência (banco ou arquivo)
Validação de CPF simplificada
Interface baseada em terminal
- Possíveis melhorias
Persistência com banco de dados (SQLite/PostgreSQL)
API REST com FastAPI
Interface web (React)
Validação completa de CPF
Sistema de autenticação
Testes automatizados (pytest)

📌 Conclusão

Este projeto demonstra a aplicação prática de conceitos fundamentais de POO em Python, com foco em organização, clareza e preparação para evolução em sistemas reais.

- Autor

Desenvolvido por André Sellare