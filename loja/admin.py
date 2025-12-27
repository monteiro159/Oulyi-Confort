from django.contrib import admin
from .models import Produto, Categoria

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco_atual', 'categoria', 'lancamento')
    list_filter = ('categoria', 'lancamento')
    search_fields = ('nome',)

admin.site.register(Categoria)