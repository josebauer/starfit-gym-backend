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
alunos = [
  {
    "nome": "Josnei Rodrigues",
    "cpf": "123.456.787-00",
    "telefone": "(47) 99777-0000",
    "email": "josnei@outlook.com",
    "endereco": "Rua Caetano Costa, nº 144, Centro - Canoinhas/SC",
    "data_nascimento": "10/10/2000"
  },
  {
    "nome": "Pedro da Silva",
    "cpf": "000.432.874-10",
    "telefone": "(47) 90290-1222",
    "email": "predosilva@gmail.com",
    "endereco": "Rua Coronel Albuquerque, nº 144, Centro - Canoinhas/SC",
    "data_nascimento": "10/01/1992"
  }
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

def cadastrar_aluno(request):
  nome = None
  cpf = None
  telefone = None
  email = None
  endereco = None
  data_nascimento = None
  novo_aluno = None
  
  if request.method == 'POST':
    nome = request.POST.get("nome")
    cpf = request.POST.get("cpf")
    telefone = request.POST.get("telefone")
    email = request.POST.get('email')
    endereco = request.POST.get('endereco')
    data_nascimento = request.POST.get('data_nascimento')
    
    novo_aluno = { 
      'nome': nome,
      'cpf': cpf,
      'telefone': telefone,
      'email': email,
      'endereco': endereco,
      'data_nascimento': data_nascimento
    }
    
    alunos.append(novo_aluno)
  
  return render(request, 'form_cadastro_aluno.html', {
    'novo_aluno': novo_aluno,
    'nome': nome,
    'cpf': cpf,
    'telefone': telefone,
    'email': email,
    'endereco': endereco,
    'data_nascimento': data_nascimento
  })

def listar_alunos(request):
  return render(request, 'listar_alunos.html', {'alunos': alunos})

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
    
def mostrar_pagina_inicial(request):
  return render(request, 'home.html')
