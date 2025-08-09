from servicos import *

criar_tabelas()

# cadastrar_pessoa(primeiro_nome='teste', sobrenome='testee', data_de_nascimento='2005-10-10', ddd=11, email='tais@gmail.com')

# remover_pessoa(email='nananana@gmail.com')

# atualizar_pessoa(email='teste@gamil.com', novo_primeiro_nome='Karla', novo_sobrenome='Alvez', nova_data_de_nascimento='2000-05-12', novo_ddd=52)

while True:
  print('''
(1) - cadastrar 
(2) - sair       
''')
  
  opcao = str(input('Digite a opção escolhida: '))

  if opcao == '1':
    primeiro_nome_input = str(input('Digite o primeiro nome do usuário: '))
    sobrenome_input = str(input('Digite o sobrenome do usuário: '))
    data_de_nascimento_input = str(input('Digite a data de nascimento do usuário(YYYY-MM-DD): '))
    ddd_input = int(input('Digite o ddd do usuário: '))
    email_input = str(input('Digite o e-mail do usuário: '))

    cadastrar_pessoa(primeiro_nome=primeiro_nome_input, sobrenome=sobrenome_input,
                     data_de_nascimento=data_de_nascimento_input, ddd=ddd_input,
                     email=email_input)
    
  elif opcao =='2':
    break



