import bcrypt
import os
from dotenv import load_dotenv
load_dotenv()

class Tabledatabase:
  def __init__(self,banco):
    self.banco = banco

  def criar_tabelas(self):
    self.criar_tabela_usuarios()
    self.criar_administrador()

  def criar_tabela_usuarios(self):
    self.banco.executar("""
       CREATE TABLE IF NOT EXISTS usuarios (
       id INT AUTO_INCREMENT PRIMARY KEY,
       nome VARCHAR(255) NOT NULL,
       email VARCHAR(255) UNIQUE NOT NULL,
       senha VARCHAR(255) NOT NULL,
       perfil VARCHAR(100) NOT NULL default 'usuario'
       )
    """)

  def criar_administrador(self):
    senha_adm = os.getenv("DB_SENHA_ADMINISTRADOR")
    resultado = self.banco.consultar_um("""SELECT id FROM usuarios WHERE perfil = %s""",("administrador",))
    if not resultado:
      senha_hash = bcrypt.hashpw(senha_adm.encode(), bcrypt.gensalt()).decode()

      self.banco.executar("""
     INSERT INTO usuarios 
     (
     nome,
     email,
     senha,
     perfil
     )
     VALUES
     (
      %s,
      %s,
      %s,
      %s
     )
     """,("fernandoadm","adminando@gmail.com",senha_hash,"administrador"))