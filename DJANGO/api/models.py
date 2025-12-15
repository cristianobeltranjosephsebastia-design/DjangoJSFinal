from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=150)
    pdf_password = models.CharField(max_length=100)

    class Meta:
        db_table = 'users'   
