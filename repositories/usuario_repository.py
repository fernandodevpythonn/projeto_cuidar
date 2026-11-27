

class UsuarioRepository:
  def __init__(self,banco):
    self.banco = banco

  def buscar_por_usuario(self,email):
    return self.banco.consultar_um(
     """
     SELECT 
      id,
      nome,
      email,
      senha,
      perfil
     FROM usuarios
     WHERE email = %s
     """,(email,)
    )
