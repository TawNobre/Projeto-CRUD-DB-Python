from conexao import bancoDeDados
from peewee import *

class BaseModel(Model):
  class Meta:
    database = bancoDeDados

class Pessoa(BaseModel):
  primeiro_nome = CharField(max_length=50)
  sobrenome = CharField(max_length=50)
  data_de_nascimento = DateField()
  ddd = IntegerField()
  email = CharField(max_length=60, unique= True)

  def __str__(self):
    return f'{self.primeiro_nome} {self.sobrenome} {self.dataDeNascimento} {self.ddd} {self.email}'

class Endereco(BaseModel):
  pessoa = ForeignKeyField(Pessoa, backref='enderecos')
  rua = CharField(max_length=70)
  cidade = CharField(max_length=60)
  cep = CharField(max_length=8)

  def __str__(self):
    return f'{self.rua} {self.cidade} {self.cep}'


