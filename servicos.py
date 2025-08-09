from models import Pessoa, Endereco, bancoDeDados

def criar_tabelas():
  bancoDeDados.connect()
  bancoDeDados.create_tables([Pessoa, Endereco])

def cadastrar_pessoa(primeiro_nome,sobrenome, data_de_nascimento, ddd, email):
    return Pessoa.create(primeiro_nome = primeiro_nome, sobrenome = sobrenome, data_de_nascimento = data_de_nascimento, ddd = ddd, email = email)

def listar_pessoas():
  return list(Pessoa.select())

def remover_pessoa(email):
  Pessoa.delete().where(Pessoa.email==email).execute()

def atualizar_pessoa(email, novo_primeiro_nome, novo_sobrenome, nova_data_de_nascimento, novo_ddd):
   return Pessoa.update(primeiro_nome = novo_primeiro_nome, sobrenome=novo_sobrenome, data_de_nascimento=nova_data_de_nascimento, 
                        ddd=novo_ddd).where(Pessoa.email == email).execute()


