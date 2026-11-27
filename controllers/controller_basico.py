from controllers.base_controller import BaseController
from flask import render_template

class ControllerBasico(BaseController):
  def __init__(self,app):
    self.rotas = [
      # """hasattr irá reconhecer e percorrerá este atributo (rota in self.rotas)"""
      ('/','home',self.proteger_rota(self.pagina_inicial)),
      ('/paginalogin','paginalogin',self.pagina_login)
    ]
    super().__init__(app)
    # """app irá herdar"""

  def pagina_inicial(self):
    return render_template("pagina_inicial.html")

  def pagina_login(self):
    return render_template("login/pagina_login.html")