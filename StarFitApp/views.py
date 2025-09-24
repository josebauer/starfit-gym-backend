from django.shortcuts import render

planos = [
  {
    "nome": 'Muscalação Basic M', 
    "duracao": 'Mensal', 
    "descricao": 'Plano básico de musculação', 
    "preco": 120.00
  },
  {
    "nome": 'Muscalação Basic T', 
    "duracao": 'Trimestral', 
    "descricao": 'Plano básico de musculação', 
    "preco": 120.00
  },
  {
    "nome": 'Muscalação Basic S', 
    "duracao": 'Semestral', 
    "descricao": 'Plano básico de musculação', 
    "preco": 120.00
  },
  {
    "nome": 'Muscalação Basic A', 
    "duracao": 'Anual', 
    "descricao": 'Plano básico de musculação', 
    "preco": 1200.00
  },
]

def cadastrar_plano(request):
  nome = None
  duracao = None
  descricao = None
  preco = None
  novo_plano = None
  
  if request.method == 'POST':
    nome = request.POST.get("nome")
    duracao = request.POST.get("duracao")
    descricao = request.POST.get("descricao")
    preco = request.POST.get('preco')
    preco = float(preco)
    
    novo_plano = { 
      'nome': nome,
      'duracao': duracao,
      'descricao': descricao,
      'preco': preco
    }
    
    planos.append(novo_plano)
  
  return render(request, 'form_cadastro_plano.html', {
    'novo_plano': novo_plano,
    'nome': nome,
    'duracao': duracao,
    'descricao': descricao,
    'preco': preco
  })

def listar_planos(request):
  return render(request, 'listar_planos.html', {'planos': planos})

def calcular_imc(request):
  imc = None 
  classificacao = None
  
  aluno = None
  peso = None 
  altura = None
  
  if request.method == 'POST': 
    aluno = request.POST.get("aluno")
    peso = float(request.POST.get("peso"))
    altura = float(request.POST.get("altura"))
    
    imc = float(peso / (altura ** 2))

    if imc < 18.5:
      classificacao = 'Abaixo do peso'
    elif imc <= 24.9:
      classificacao = 'Peso normal'
    elif imc <= 29.9:
      classificacao = 'Sobrepeso'
    elif imc <= 34.9:
      classificacao = 'Obesidade grau I'
    elif imc <= 39.9:
      classificacao = 'Obesidade grau II'
    else:
      classificacao = 'Obesidade grau III ou mórbida'
  
  return render(request, 'form_imc.html', 
    {
      'aluno': aluno, 
      'imc': imc, 
      'classificacao': classificacao,
      'peso': peso,
      'altura': altura  
    }
  )
    
    
  
