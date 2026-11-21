import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()
from mysql.connector import Error

class Connection:
  def __init__(self):
    nome_banco = os.getenv("DB_NAME")
    try:
      conexao = mysql.connector.connect(
        host = os.getenv("DB_HOST"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        port = int(os.getenv("DB_PORT"))
      )
      cursor = conexao.cursor()
      cursor.execute("""SELECT COUNT(*) FROM information_schema.schemata WHERE SCHEMA_NAME = %s""",(nome_banco,))
      resultado_num = cursor.fetchone()[0]
      if resultado_num == 0:
        cursor.execute(f"CREATE DATABASE `{nome_banco}`")
        print(f"Banco de dados {nome_banco} criado com sucesso")

      self.conexao = mysql.connector.connect(
        user = os.getenv("DB_USER"),
        host = os.getenv("DB_HOST"),
        password = os.getenv("DB_PASWORD"),
        database = nome_banco,
        port = int(os.getenv("DB_PORT"))
      )
      self.cursor = self.conexao.cursor()

    except Exception as e:
      print(f"Erro ao fazer conexão {e}")
      raise

  def executar(self,sql,parametros=None):
    self.cursor.execute(sql,parametros or ())
    self.conexao.commit()

  def consultar_um(self,sql,parametros=None):
    self.conexao.commit()
    self.cursor.execute(sql,parametros or ())
    return self.cursor.fetchone()

  