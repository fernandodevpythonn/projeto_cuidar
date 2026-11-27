from database.connection import Connection
from database.table import Tabledatabase

from controllers.controller_basico import ControllerBasico
from controllers.login_controller import Logincontroller
from flask import Flask
from dotenv import load_dotenv
import os
load_dotenv()

app = Flask(__name__)

secret_key = os.getenv("SECRET_KEY")
app.secret_key = secret_key

db = Connection()
table = Tabledatabase(db)
table.criar_tabelas()

ControllerBasico(app)
Logincontroller(app)
if __name__ == "__main__":
  app.run(debug=os.getenv("DEBUG","false").lower() == "true")