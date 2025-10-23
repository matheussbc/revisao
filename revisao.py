#01
def login(email, senha):
    if email == "admin" and senha == "admin":
        return True
    else:
        return False

#02
def aplicar_desconto(preco):
    desconto = preco * 0.10
    preco_final = preco - desconto
    return preco_final

#03

from função import verificar_acao

valor = float(input("Digite o valor da ação: "))
mensagem = verificar_acao(valor)
print(mensagem)

#04

def verificar_idade(idade):
    if idade >= 18:
        return "Maior de idade"
    else:
        return "Menor de idade"

#05

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc >= 18.5 and imc <= 24.9:
        return "Peso normal"
    else:
        return "Acima do peso"

#06

def adicionar_imposto(preco):
    imposto = preco * 0.15
    preco_final = preco + imposto
    return preco_final

#try except 01

try:
    num1 = float(input("digite o primeiro número: "))
    num2 = float(input("digite o segundo número: "))
    resultado = num1 / num2
    print("resultado da divisão:", resultado)
except ZeroDivisionError:
    print("erro: não é possível dividir por zero")

#02

try:
    numero = int(input("digite um número inteiro: "))
    print("você digitou:", numero)
except ValueError:
    print("erro: você não digitou um número válido")


#03

try:
    num1 = int(input("digite um número inteiro: "))
    num2 = int(input("digite outro número inteiro: "))
    resultado = num1 / num2
    print("resultado:", resultado)
except ValueError:
    print("erro: você digitou algo que não é número")
except ZeroDivisionError:
    print("erro: não é possível dividir por zero")

#04

def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "erro: divisão por zero não é permitida"










