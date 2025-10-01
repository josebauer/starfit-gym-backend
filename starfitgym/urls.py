from django.contrib import admin
from django.urls import path
from StarFitApp.views import cadastrar_plano, listar_planos, calcular_imc, cadastrar_aluno, listar_alunos, mostrar_pagina_inicial

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cadastrar-plano', cadastrar_plano, name='cadastrar-plano'),
    path('listar-planos', listar_planos, name='listar-planos'),
    path('calcular-imc', calcular_imc, name='calcular-imc'),
    path('cadastrar-aluno', cadastrar_aluno, name='cadastrar-aluno'),
    path('listar-alunos', listar_alunos, name='listar-alunos'),
    path('', mostrar_pagina_inicial, name='mostrar_pagina_inicial')
]
