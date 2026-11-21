from database.connection import Connection
from database.table import Tabledatabase
from controllers.controller_basico import ControllerBasico
from flask import Flask
from dotenv import load_dotenv
import os
load_dotenv()


app = Flask(__name__)

db = Connection()
table = Tabledatabase(db)
table.criar_tabelas()

ControllerBasico(app)
if __name__ == "__main__":
  app.run(debug=os.getenv("DEBUG","false").lower() == "true")