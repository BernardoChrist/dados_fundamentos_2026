#Escreva um programa que leia a temperatura em Celsius e retorne o valor em Fahrenheit
#F = C x 1,8 + 32
#Para que você consiga converter de grau Celsius para Fahrenheit:
#basta multiplicar a temperatura em graus Celsius por 1,8 e somar 32.

temperatura_celsius = float(input("Digite a temperatura em Graus Celsius: "))

temperatura_fahrenheit = temperatura_celsius * 1.8 + 32

print(f"A temperatura em Fahrenheit é{temperatura_fahrenheit: .1f} graus")