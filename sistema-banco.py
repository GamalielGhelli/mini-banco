# Módulo principal do Aplicação

# Importa a classe banco responsável por gerencias clientes e contas
from operacoes.banco import Banco

# Importa exceções personalizadas usadas no fluxo de operações
from utilitarios.exceptions import (
  ContaInexistenteError,
  SaldoInsuficienteError,
)

# Função que exibe o menu principal da aplicação

def menu_principal():

  print("\n--- Mini banco - Sistema Bancário Digital---\n")
  print("1. Adicionar Cliente")
  print("2. Criar Conta")
  print("3. Acessar conta")
  print("4. Sair\n")

# Retorna a opção digitada pelo usuário
  return input("Escolha uma opção:")

# Função que exibe o menu de operações de uma conta especifica
def menu_conta(banco):

  try:

    # Solicita ao usuário o número da conta
    numero_conta = int(input("Digite o número da conta:"))

    # Busca a conta do banco: pode gerar exceção se não existir
    conta = banco.buscar_conta(numero_conta)

    # Loop de operação dentro da conta
    while True:

      print(f"\n--- Operações para Conta N° {conta._numero} ---")
      print(f"Clinete: {conta._cliente.nome} | Saldo: R${conta.saldo:.2f}")
      print("1. Depositar")
      print("2. Sacar")
      print("3. Ver Extrato")
      print("4. Voltar ao Menu Principal")

      # Lê a opção do usuário
      opcao = input("Escolha uma oção:")

      if opcao == '1':

        # Depositar valor na conta
        valor = float(input("Digite o valor para depósito: "))
        conta.depositar(valor)

      elif opcao == '2':

        # Tenta realizar um saque
        try:

          valor = float(input("Digite o valor para saque: "))
          conta.sacar(valor) # Polimorfismo: depende do tipo de conta
        except SaldoInsuficienteError as e:
          print(f"Erro na operação: {e}")

      elif opcao == '3':

        # Exibe o extrato da conta
        conta.extrato()

      elif opcao == '4':

        # Sai do menu da conta e retorna ao menu principal
        break
      
      else:
        print("Opção inválida. Tente novamente.")

  # Exceção caso a conta não exista
  except ContaInexistenteError as e:
    print(f"Erro: {e}")

  # Exceção para entradas inválidas (não numéricas)
  except ValueError:
    print("Erro: Entrada inválida. Por favor, digite um número.")

# Função principal que controla o fluxo do sistema
def main():

  # Cria o objeto Banco
  banco = Banco("Banco Digital Ghellis")

  # Loop principal do sistema
  while True:
    opcao = menu_principal()

    if opcao == '1':
      #Adicionar um novo Cliente
      nome = input("Digite o nome do Cliente: ")
      cpf = input("Digite o CPF do cliente: ")
      banco.adicionar_cliente(nome, cpf)

    elif opcao == '2':

      # Cria uma nova conta vinculada a um clieinte existente
      cpf = input("Digite o CPF do cliente para vincular a conta: ")
      cliente = banco._clientes.get(cpf)

      if cliente:

        tipo = input("Digite o tipo de conta (corrente/poupanca): ")
        banco.criar_conta(cliente, tipo)
      else:
        print("Cliente não encontrado. Cadastre o cliente primeiro.")

    elif opcao == '3':

      # Abre o menu de operações de uma conta
      menu_conta(banco)

    elif opcao == '4':

      # Encerra o programa
      print("\nObrigado por usar o nosso sistema. Até logo!\n")
      break

    else:
      print("\nOpção inválida. Por favor, tente novamente.\n")

# Ponto de entrada da aplicação
if __name__ == "__main__":
  main()
