#jogo jokenpô 900
from random import randint
import os
opcao = 0
lista7 = ['1','2','3']
lista8 = [1,2,3]
lista9 = ["1","2","3"]
def menu():
    lista6 = [1,2,3]
    print('         [ 1 ]JOGAR')
    print('         [ 2 ]CREDITOS')
    print('         [ 3 ]SAIR')
    print()
    opcao = input("         escolha uma opcao   ")
    
    if opcao == "1":
        if 1 in lista6:
            os.system('clear')
            jogo()
    elif opcao == "2":
        creditos()
    elif opcao == "3":
        os.system('clear')
        print('            ENCERRANDO GAME...')
    elif opcao not in lista6:
        os.system('clear')
        opcao = str(input('Erro,digite uma opcao valida!\nTecle [Enter] para continuar  '))
        os.system('clear')
        menu()

def jogo():
    while True:
        try:
            computador=randint(1,3)
            print('               Jogo jokenpô')
            interface()
            print('           [PEDRA PAPEL TESOURA]')
            interface()
            print('  \n          [ 1 ]pedra\n          [ 2 ]papel\n          [ 3 ]tesoura')
            jogador1 = input('  \n          escolha uma opção  ')
            jogador = int(jogador1)
            
            if jogador== 1 and computador== 1:
                print('\n          pedra com pedra\n          [jogo empatado]')
                interface2()
                opcao=str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                
            elif jogador==1 and computador==2:
                print('\n          pedra com papel\n          [computador ganhou com papel]')
                interface2()
                opcao=str(input("\n          digite Enter para continuar\n999 menu           "))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                    
            elif jogador ==1 and computador ==3:
                print('\n          pedra com tesoura\n          [você ganhou com pedra]')
                interface2()
                opcao=str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                    
            elif jogador==2 and  computador==1:
                print('\n          papel com pedra\n          [você ganhou com papel]')
                interface2()
                opcao=str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                    
            elif jogador==2 and computador==2:
                print('\n          papel com papel\n          [jogo empatado]')
                interface2()
                opcao = str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                    
            elif jogador==2 and computador==3:
                print('\n          papel com tesoura\n          [computador ganhou com tesoura]')
                interface2()
                opcao = str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                    
            elif jogador==3 and computador==1:
                print('\n          tesoura com pedra\n          [computador ganhou com pedra]')
                interface2()
                opcao = str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                  
            elif jogador==3 and computador==2:
                print('\n          tesoura com papel\n          [você ganhou com tesoura]')
                interface2()
                opcao = str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                         
            elif jogador==3 and computador ==3:
                print('\n          tesoura com tesoura\n          [jogo empatado]')
                interface2()
                opcao = str(input('\n          digite Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                        
            #se o usuario digitar
            #um numero alem de 1|2|3         
            elif jogador1!=1 or jogador1!=2 or jogador1!=3:
                #jogador1 = 10
                interface2()
                opcao=str(input('\n       Opção errada!\n       tecle Enter para continuar\n999 menu           '))
                if opcao == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
               
        except ValueError:
            if jogador1!=1 or jogador1!=2 or jogador1!=3 or jogador1 != '999':
                interface2()
                entrada=str(input('\n      Erro!digite uma opcao válida\n      tecle Enter para continuar\n999 menu           '))
                if entrada == '999':
                    os.system('clear')
                    menu()
                else:
                    os.system('clear')
                   
def creditos():
    print()
    os.system('clear')
    interface()
    print('        Desenvolvido por dmb 0110')
    interface()
    interface2()
    interface2()
    opcao = str(input('tecle [Enter] para voltar       '))
    os.system('clear')
    menu()
    
def interface2():
    print('\n'*7)
    
def interface():
    print("="*43)
    
menu()
    