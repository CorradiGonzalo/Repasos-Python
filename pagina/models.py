from django.db import models

class Tema(models.Model):
    titulo = models.CharField(max_length=100)
    completado = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
