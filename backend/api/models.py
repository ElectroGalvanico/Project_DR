from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):

    # Aca se crean los modelos, o sea las clases con funciones para
    # agregar funcionalidades. En este caso es la habilidad de crear notas
    # con un titulo, contenido, fecha de creacion y autor.

    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    
    def __str__(self):
        
    #Esta funcion retorna un string con el titulo de la nota, para que sea mas
    #facil identificarla en el admin de django como texto y no como el nombre
    #de una instancia. 

        return self.title

