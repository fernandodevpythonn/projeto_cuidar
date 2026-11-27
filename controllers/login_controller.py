from flask import render_template,request,redirect,url_for,session
from services.usuario_service import UsuarioService
from database.connection import Connection
from repositories.usuario_repository import UsuarioRepository
from controllers.base_controller import BaseController

class Logincontroller(BaseController):
  def __init__(self,app):
    self.rotas = [
      ('/login','login',self.login),
      ('/entrar','entrar',self.entrar,['POST']),
    ]
    super().__init__(app)

    self.banco = Connection()
    self.usuario_repository = UsuarioRepository(self.banco)
    self.usuario_service = UsuarioService(self.usuario_repository)

  def login(self):
    # verifica se está logado
    if session.get("usuario_logado"):
      return redirect(
        url_for("home")
      )

    return render_template("login/pagina_login.html")


  def entrar(self):
    # funcao para realizar o login

    email = request.form.get("email")
    senha = request.form.get("senha")

    if not email or not senha:
      erro = "email ou senha incorretos"

      return render_template(
        "login/pagina_login.html",
        erro = erro
      )

    usuario_valido = self.usuario_service.autenticar(email,senha)

    if usuario_valido:
      session["usuario_logado"] = True
      session["usuario_id"] = usuario_valido["id"]
      session["usuario"] = usuario_valido["usuario"]
      session["perfil_logado"] = usuario_valido["perfil"]

      return redirect(
        url_for("home")
      )
    else:
      erro = "email ou senha invalidos"

      return render_template("login/pagina_login.html",erro=erro)