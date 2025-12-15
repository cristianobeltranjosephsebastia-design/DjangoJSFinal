from django.db import models
from api.models import User

class PdfReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"PDF de {self.user.email if self.user else 'sin usuario'}"
