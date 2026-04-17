#EX1
print("EX1")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
print ("Media: ", (n1 + n2) / 2)

#########################
#
#EX2
print("EX2")
c = float(input("Comprimento: "))
l = float(input("Largura: "))
print("Area: ", c * l)
print("Perimetro: ", 2 * (c + l))

##########################
#
#EX3
print("EX3")
valor = float(input("Valor por Kg: "))
peso = float(input("Peso (Kg): "))
print("total a pagar: ", valor * peso)

##########################
#
#EX4
print("EX4")
preco = float(input("Preço: "))
print("Preço com desconto: ", preco * 0.9)

##########################
#
# EX5
print("EX5")
salario = float(input("Salário fixo: "))
vendas = float(input("Vendas: "))
comissao = vendas * 0.04
print("Comissão:", comissao)
print("Salário final:", salario + comissao)

########################
#
# EX6
print("EX6")
reais = float(input("Valor em reais: "))
cotacao = float(input("Cotação do dólar: "))
print("Em dólares:", reais / cotacao)

########################
#
# EX7
print("EX7")
num = int(input("Número até 3 dígitos: "))
print("Centena:", num // 100)
print("Dezena:", (num % 100) // 10)
print("Unidade:", num % 10)

########################
#
# EX8
print("EX8")
A = int(input("A: "))
B = int(input("B: "))
A, B = B, A
print("Novo A:", A)
print("Novo B:", B)

########################
#
# EX9
print("EX9")
s = int(input("Segundos: "))
h = s // 3600
m = (s % 3600) // 60
s = s % 60
print(h, "horas", m, "minutos", s, "segundos")

########################
#
# EX10
print("EX10")
d = float(input("Distância (km): "))
v = float(input("Velocidade (km/h): "))
t = d / v
h = int(t)
m = int((t - h) * 60)
print("Tempo:", h, "horas e", m, "minutos")