import bcrypt


class UsuarioService:
  def __init__(self,repository):
    self.repository = repository

  def autenticar(self,email,senha):
    resultado = self.repository.buscar_por_usuario(email)

    if not resultado:
      return None

    # pegando dados do usuario
    usuario_id = resultado[0]
    nome_usuario = resultado[1]
    email_usuario = resultado[2]
    senha_hash = resultado[3]
    perfil_usuario = resultado[4]

    senha_valida = bcrypt.checkpw(
      # pega a senha da funcao autentica e criptografa
      senha.encode(),
      senha_hash.encode()
    )

    if not senha_valida:
      return None

    # adiciona os valores na sessao
    return {
      "id": usuario_id,
      "usuario": nome_usuario,
      "email": email_usuario,
      "perfil": perfil_usuario
    }