#1.Escreva um programa que imprima a tabuada (Multiplicação) de um número inteiro informado pelo usuário. Imprima a tabuada de maneira organizada.

n = int(input("Digite um número inteiro para a tabuada:"))

print(f"\nTabuada do número{n}")
print("-" * 20)

for i in range (1,11):
    resultado= n * i
    print(f"{n} x {i:2}={resultado}")

    print(f"-" * 20)

#2.Escreva um programa que calcule o fatorial de um número inteiro informado pelo usuário.

n = int(input("Digite um número inteiro para a análize de fatorial:"))
if n<0:
    print ("Não existe fatorial para número negativo.")
else: fatorial = 1 
for i in range (1, n + 1):
    fatorial *=i
print(f"o fatorial de {n} é {fatorial}.")

#3.Escreva um programa que leia uma sequência de números inteiros informados pelo usuário e imprima os números primos dessa sequência.

numeros =list(map(int, input("digite uma sequência de números inteiros separados por espaço: ").split()))

print(f"números primos da sequencia:")
for num in numeros:
    if num > 1:eh_primo = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            eh_primo = False 
            break
        if eh_primo:
            print(num,end=" ")       
            print("\n")

#4.Escreva um programa que leia uma sequência de números inteiros informados pelo usuário e imprima os números ímpares dessa sequência.

numeros =list(map(int, input("digite uma sequência de números inteiros separados por espaço: ").split()))

print("números ímpares da sequência:")

for num in numeros:

    if num % 2 !=0:

        print(num, end=" ") 

        print("\n")


#5.Escreva um programa que leia uma sequência de números inteiros informados pelo usuário e imprima a quantidade de números negativos.
numeros = list(map(int, input("Digite números separados por espaço: ").split()))

negativos = sum(1 for num in numeros if num < 0)

print(f"Quantidade de números negativos: {negativos}\n")


#6.Jogo de Adivinhação Crie um jogo onde o programa escolhe um número aleatório entre 1 e 100. O jogador deve tentar adivinhar o número.

import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("Jogo de Adivinhação - Descubra o número de 1 a 100!")

while True:
    tentativa = int(input("Digite seu palpite: "))
    tentativas += 1

    if tentativa < numero_secreto:
        print("O número é MAIOR!")
    elif tentativa > numero_secreto:
        print("O número é MENOR!")
    else:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break


#7.Número de Vogais Peça ao usuário para inserir uma frase. Usando um laço for conte e exiba quantas vogais existem na frase.
# Lembre de verificar a documentação do módulo String em busca de métodos 
# que facilitem a verificação da letra ser vogal.

frase = input("Digite uma frase: ")
vogais = "aeiouáéíóúàèìòùâêîôûãõAEIOUÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÃÕ"
contador = 0

for letra in frase:
    if letra in vogais:
        contador += 1

print(f"A frase contém {contador} vogais.")



