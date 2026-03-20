from django.contrib import admin
from .models import Livru

class LivruAdmin(admin.ModelAdmin):
    list_display = ('titulu', 'autor', 'tinan_publikasaun', 'stock')
    list_filter = ('autor', 'tinan_publikasaun')
    search_fields = ('titulu', 'autor', 'tinan_publikasaun')


admin.site.register(Livru, LivruAdmin)


