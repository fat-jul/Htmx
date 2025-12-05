from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name}"


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    created_at = models.DateField(auto_now_add=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='employes'
    )
    
    class Meta:
        unique_together = ('company','name')
        
    def __str__(self):
        return f"{self.name} - {self.email}"