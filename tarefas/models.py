from django.db import models
from usuarios.models import Usuario  # Importando o novo model

class Tarefa(models.Model):
    # ... seus campos anteriores ...
    usuario_responsavel = models.ForeignKey(
        Usuario, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )