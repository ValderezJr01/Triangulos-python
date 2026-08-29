print('Vamos saber se é um triângulo equilátero ou escaleno?')

# Entrada dos dados
l1 = int(input('Escreva o primeiro número: '))
l2 = int(input('Escreva o segundo número: '))
l3 = int(input('Escreva o terceiro número: '))

# Verificações
tri = (l1 < l2 + l3) and (l2 < l1 + l3) and (l3 < l1 + l2)
eq = (l1 == l2) and (l2 == l3)
es = (l1 != l2) and (l2 != l3) and (l1 != l3)

# Resultados
print(f'Pode formar um triângulo? {tri}')
print(f'O triângulo é equilátero? {eq}')
print(f'O triângulo é escaleno? {es}')
