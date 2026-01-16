from random import randint

p1= "Do que é feito o mar?"
p2= "Que animal gosta de mel?"
p3= "Para que serve um lápis?"
p4 = "Quanto é 1+1?"

perguntas = [p1, p2, p3, p4]
res = ["Agua","Abelha","Escrever","2"]
lista_auxiliar= []

soma=0
errou= False

while errou == False:
    x = randint(0,3)
    if soma == 1000:
        print()
        print("Ganhaste!")
        break

    if x not in lista_auxiliar:
        resposta = input(perguntas[x])
        lista_auxiliar.append(x)
        if resposta.title() == res[x]:
            print("Acertaste!")
            soma += 250
        else:
            print("Erraste!")
            errou = True