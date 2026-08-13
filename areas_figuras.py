import math # importando a biblioteca math para calcular o circulo
#perguntando as medidas
lado = float(input('Qual é o comprimento de um lado do quadrado? '))
#calculando a area
area_quadrado = lado ** 2

print('A área do quadrado é: ', area_quadrado,'cm²')
print('A area em metros quadrados: ',(area_quadrado/10000),'m²')# conversão de centimetros para metros
print()
comprimento = float(input('Qual é a comprimento do retângulo? '))

largura = float(input('Qual é a largura do retângulo? '))
#calculando a area
area_retangulo = comprimento * largura

print('A área do retângulo é: ', area_retangulo,'cm²')
print('A area em metros quadrados: ',(area_retangulo/10000),'m²')# conversão de centimetros para metros
print()
raio = float(input('Qual é o raio do circulo? '))
#calculando a area usando pi
area_circulo = math.pi * (raio ** 2)

print('A área do circulo é: ',area_circulo,'cm²')
print('A area em metros quadrados: ',(area_circulo/10000),'m²')# conversão de centimetros para metros