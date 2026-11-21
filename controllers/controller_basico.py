from controllers.base_controller import BaseController
from flask import render_template

class ControllerBasico(BaseController):
  def __init__(self,app):
    self.rotas = [
      """hasattr irá reconhecer e percorrerá este atributo (rota in self.rotas)"""
      ('/','home',self.pagina_inicial)
    ]
    super().__init__(app)
    """app irá herdar"""

  def pagina_inicial(self):
    return render_template("pagina_inicial.html")