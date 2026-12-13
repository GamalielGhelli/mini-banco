# Importa classe abstrata e o decorador para métodos abstratos.
from abc import ABC, abstractmethod

# Importa a classe datetime para registrar data e hora das trsansações
from datetime import datetime

#Importa excecoes personalizado para saldo insuficiente
from utilitarios.exceptions import SaldoInsuficienteError


#Define a classe abstrata conta, que serve como base para outros tipos de conta
class Conta(ABC):

  """
  Calasse base abstrata para conta bancárias
  Herança e Encapsulamento.
  """

  _total_contas = 0

  #Metodo construtor que inicia o atributo da classe
  def __init__(self, numero: int, cliente):

    #Numero da conta, atributo protegido
    self._numero = numero

    #Saldo da conta, inicializado cem 0.0 (atributo protegido)
    self._saldo = 0.0

    #Referencia ao cliente dono da conta
    self._cliente = cliente

    #Lista par armazenar histórico de transacoes
    self._historico = []

    Conta._total_contas += 1

  #Propriedade para acessar o saldo de forma controlada
  @property
  def saldo(self):
    """Getter para o saldo, permitindo acesso controlado """
    return self._saldo

  #Metodo de classe para consultar o numero total de contas
  @classmethod
  def get_total_contas(cls):
    """Metodo de classe para obter o numero total de contas criadas"""
    return cls._total_contas

  #Metodo para realisar depositos
  def depositar(self, valor: float):

    #Adiciona um valor ao saldo da conta
    if valor > 0:

      #Incrementa o saldo
      self._saldo += valor

      #Registra a transação no historico com data e hora
      self._historico.append((datetime.now(), f"Depósito de R${valor:.2f}"))
      print(f"Depósito de R${valor:.2f} realizado com sucesso")

    else:
      print("Valor de desótio inválido")
  
  #Metdodo abstrato que deve ser implementado pelas subclasses
  @abstractmethod
  def sacar(self, valor: float):
    """Metodo abstrato para sacar um valor, deve ser implementado pelas subclasses"""    

#Metodo para exibir o extrato da conta
  def extrato(self):
    """Exibe o extrato da conta"""
    print(f"\n ---Extrato da Conta N° {self._numero} ---")
    print(f"Cliente: {self._cliente}")
    print(f"Saldo atual da R$:{self._saldo:.2f}")
    print("Histórico de Transações:")

    #Caso não haja transações registradas
    if not self._historico:
      print("Nenhuma trasação registrada.")

    for data, transacao in self._historico:
      print(f"- {data.strftime('%d/%m/%Y %H:%M:%S')}: {transacao}")
    print("----------------------------------\n") 

#Define a subclasse ContaCorrente
class ContaCorrente(Conta):

  """
  Sub classe que representa uma conta corrente.
  Demonstra polimorfismo ao sobrescrever o método sacar.
  """

  def __init__(self, numero: int, cliente, limite: float = 500.0):

    # Chama o construtor da classe base
    super().__init__(numero, cliente)

    # Define o limite do cheque especial
    self.limite = limite

  def sacar(self, valor: float):
    
    """Permite saque utilizando o saldo da conta mais o limite."""

    if valor <= 0:
      print("Valor do saque inválido")
      return

    # Calcula o saldo disponível (saldo + limite)
    saldo_disponivel = self.saldo + self.limite

    # Caso o valor do saque ultrapasse o saldo disponível
    if valor > saldo_disponivel:
      raise SaldoInsuficienteError(saldo_disponivel, valor, "Saldo e limite insuficiente.")

    # Deduz o valor do saque do saldo
    self._saldo -= valor

    # Registra a transação no histórico
    self._historico.append((datetime.now(), f"Saque de R${valor:.2f}"))
    print(f"Saque de R${valor:.2f} realizado com sucesso.")

#Define a Subclasse ContaPoupanca
class ContaPoupanca(Conta):
  """Subclasse que representa uma conta poupança."""

  # Construtor de poupança, herda do construtor base
  def __init__(self, numero: int, cliente): 
    super().__init__(numero, cliente)

  # Implementação do método sacar apenas com o saldo disponível
  def sacar(self, valor: float):

    # Permite saque apenas se houver saldo suficiente na conta.
    if valor <= 0:
      print("Valor de saque inválido.")
      return

    # Verifica se há saldo suficiente.
    if valor > self._saldo:
      raise SaldoInsuficienteError(self._saldo, valor)

    # Deduz o valor do saldo
    self._saldo -= valor

    # Registra transação no histórico.
    self._historico.append((datetime.now(), f"Saque de R${valor:.2f}"))
    print(f"Saque de R${valor:.2f} realizado com sucesso.")
