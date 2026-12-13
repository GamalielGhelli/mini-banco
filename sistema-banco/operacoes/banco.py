# Módulo que define a classe principal do Banco, que gerencia clientes e contas.

# Importa a classe Cliente
from entidades.Client import Client

# Importa a classe base Conta e suas subclassses.
from entidades.Conta import Conta, ContaCorrente, ContaPoupanca

# Importa exceção personaizada para conta inexistente
from utilitarios.exceptions import ContaInexistenteError


# Define a classe Banco.
class Banco:

  """
  Classe que gerencia as operações do banco.
  Demonstra composição, pois "tem" clientes e contas
  """

  # Construtor a classe Banco
  def __init__(self, nome: str):

    # Nome do Banco
    self.nome = nome

    # Dicionário e clientes (chave: CPF, valor: objeto cliente)
    self._clientes = {}

    # Dicionário de contas (chave: número da conta, valor: objeto Conta)
    self._contas = {}


  # Método para adicionar um novo cliente ao banco.
  def adicionar_cliente (self, nome: str, cpf: str) -> Client:
    
    """ Cria e adiciona um novo cliete ao banco."""

    #Verifica se já existe cliente com o mesmo cpf.
    if cpf in self._clientes:
      print("Erro: Cliente com este CPF já cadastrado.")
      return self._clientes[cpf]

    # Cria objeto cliente e adiciona ao dicionário
    novo_cliente = Client(nome, cpf)
    self._clientes[cpf] = novo_cliente

    print(f"Cliente {nome} adicionado com sucesso!")

    return novo_cliente

  # método para criar uma conta para um cliente.
  def criar_conta(self, cliente: Client, tipo: str)-> Conta:
    
    """Cria uma nova conta para um cliente existente."""

    # Numero da nova conta será baseado no total de contas + 1
    numero_conta = Conta.get_total_contas() + 1

    # Cria conta correte se o tipo informado for "corrente"
    if tipo.lower() == 'corrente':
      nova_conta = ContaCorrente(numero_conta, cliente)

    # Cria conta poupanca se o tipo informado for "poupanca"
    elif tipo.lower() == 'poupanca':
      nova_conta = ContaPoupanca(numero_conta, cliente)

    # Caso o tipo não seja válido.
    else:
      print("Tipo de conta inválido. Ecolha 'corrente' ou 'poupanca'. ")
      return None

    # Adiciona a conta ao dicionário de contas
    self._contas[numero_conta] = nova_conta

    # Associa a conta ao cliente
    cliente.adicionar_conta(nova_conta)
    print(f"Conta {tipo} n° {numero_conta} criada para o cliente {cliente.nome}")

    return nova_conta

  # Método para buscar uma conta peo número
  def buscar_conta(self, numero_conta: int) -> Conta:

    """ Busca uma conta conta pelo seu número. """

    conta = self._contas.get(numero_conta)

    #Se não encontrar, laça exceção personalizada
    if not conta:
      raise ContaInexistenteError(numero_conta)
    return conta