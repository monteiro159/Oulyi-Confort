from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=200)
    preco_antigo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    preco_atual = models.DecimalField(max_digits=10, decimal_places=2)
    imagem_url = models.URLField(max_length=500) # Usaremos URL por enquanto para facilitar
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    lancamento = models.BooleanField(default=False)

    def __str__(self):
        return self.nome