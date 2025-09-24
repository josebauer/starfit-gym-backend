from django.contrib import admin
from django.urls import path
from StarFitApp.views import cadastrar_plano, listar_planos, calcular_imc

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cadastrar-plano', cadastrar_plano, name='cadastrar-plano'),
    path('listar-planos', listar_planos, name='listar-planos'),
    path('calcular-imc', calcular_imc, name='calcular-imc')
]
