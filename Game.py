import random


#Começar
start = input('Deseja jogar? [S/N]')

if start == 'S':
    def gerador_de_perguntas():
        #sortear um numero aleatorio
        numero1 = random.randint(1,15)
        numero2 = random.randint(1,20)
        questão = f'{numero1} x {numero2}'
        resultado = numero1 * numero2
        return questão, resultado
    #fazer 10 rodada 
    for i in range(10):
        pergunta, resposta_correta = gerador_de_perguntas()
        #mostrar resultado de cada rodada
        resposta = int(input('{} Digite a resposta: '.format(pergunta)))

        #Parabens
        if resposta == resposta_correta:
            print('Parabens')
        else:
            print('Resposta errada')    
elif start == 'N':
    print('Obrigado por jogar')































