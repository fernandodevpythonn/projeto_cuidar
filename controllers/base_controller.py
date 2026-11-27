from flask import session, redirect, url_for, abort
from functools import wraps

class BaseController:
  """
  Classe responsável por gerenciar todas as rotas
  Estrutura rotas,
  Cria rotas,
  Protege rotas
  """

  def __init__(self,app):
    self.app = app
    if hasattr(self,'rotas'):
      """Verifica se tem algo como 'rotas' dentro de SELF"""
      self.registrar_rotas()

  def registrar_rotas(self):
    """Função responsavel por registrar as rotas"""

    for rota in self.rotas:
      if len(rota) == 3:
        endereco_url, nome_rota, funcao_resposta = rota
        self.app.add_url_rule(endereco_url,nome_rota,funcao_resposta)
      elif len(rota) == 4:
        endereco_url,nome_rota,funcao_resposta,metodos = rota
        self.app.add_url_rule(endereco_url,nome_rota,funcao_resposta,methods=metodos)
      elif len(rota) == 5:
        endereco_url,nome_rota,funcao_resposta,metodos,perfil=rota
        funcao_protegida = self.proteger_rota(funcao_resposta,perfil)
        self.app.add_url_rule(endereco_url,nome_rota,funcao_protegida,methods=metodos)

  def proteger_rota(self,funcao,perfil=None):
    # """
    # Função responsável por proteger as rotas, para que não seja possível acessar uma rota
    # sem estar logado antes conforme seu perfil, se estiver logado, a funcao ignora
    # caso contrário, será redirecionado para a página de login
    # """

    @wraps(funcao)
    def rota_protegida(*args,**kwargs):
      # retorna a funcao, mas antes faz a verificacao
      if not session.get("usuario_logado"):
        return redirect(url_for("login"))

      if perfil is not None and perfil != "autenticado":
        if session.get("perfil_logado") != perfil:
          abort(403)
      return funcao(*args,**kwargs)
    return rota_protegida