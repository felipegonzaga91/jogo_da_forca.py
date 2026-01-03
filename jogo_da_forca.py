import sys
import re

palavra_secreta = input('Digite a palavra que seu oponente deve adivinhar: ')

palavra_secreta = palavra_secreta.upper()

lista_tracos = []

lista_letras_da_palavra = []

lista_acertos = []

lista_erros = []

lista_repetida = []

for letra in palavra_secreta:
    lista_tracos.append('___ ')

for letra in palavra_secreta:

    lista_letras_da_palavra.append(letra)

print('\n\n')

def imprime_forca_0():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         
                                                 |       
                                                 |      
                                                 |        
                                                 |       
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')

def imprime_forca_1():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |       
                                                 |      
                                                 |        
                                                 |       
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')

def imprime_forca_2():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |         ||
                                                 |         || 
                                                 |       
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')                                      

def imprime_forca_3():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |       //||
                                                 |      // || 
                                                 |        
                                                 |       
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')                                      

def imprime_forca_4():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |       //||\\\\
                                                 |      // || \\\\
                                                 |        
                                                 |         
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')

def imprime_forca_5():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |       //||\\\\
                                                 |      // || \\\\
                                                 |        //
                                                 |       //  
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')        

def imprime_forca_6():
    print('''                                                 ._________..
                                                 |         || 
                                                 |         Ｏ
                                                 |       //||\\\\
                                                 |      // || \\\\
                                                 |        //\\\\
                                                 |       //  \\\\
                                                /|\\
                                               / | \\''', *lista_tracos, sep = ' ')
    
    print('\n\nLETRAS ERRADAS:                             \n') ; print(*lista_erros, sep = ' - ')
    print('\n')                                                      
def imprime_forca():
    if len(lista_erros) == 0:
        imprime_forca_0()

    elif len(lista_erros) == 1:
        imprime_forca_1()

    elif len(lista_erros) == 2:
        imprime_forca_2()

    elif len(lista_erros) == 3:
        imprime_forca_3()

    elif len(lista_erros) == 4:
        imprime_forca_4()

    elif len(lista_erros) == 5:
        imprime_forca_5()

    elif len(lista_erros) == 6:
        imprime_forca_6()  

def chutar_letra():

    imprime_forca()

    chute = (input('Digite uma letra que você acha que está na palavra: '))

    if re.fullmatch(r'[a-z]', chute):    

        chute = chute.upper()

        print('\n\n')

        if chute in lista_acertos:
            print(f'\nVocê já chutou a letra {chute} - ESCOLHA OUTRA!\n') ; chutar_letra()
        
        i = 0

        while i <= len(palavra_secreta) -1:
            if chute == lista_letras_da_palavra[i]:
                lista_acertos.append(chute) 
                lista_tracos[i] =  (f' {chute} ')
                
            elif chute != lista_letras_da_palavra[i] and chute not in lista_letras_da_palavra and chute not in lista_erros:
                lista_erros.append(chute)
                break
            
            elif chute in lista_erros:
                print(f'\nVocê já chutou a letra {chute} - ESCOLHA OUTRA!\n') ; chutar_letra()
                break

            i += 1        

        ganhou()

        perdeu()
    else:     
        
        print(f'\n{chute} não é uma letra - Por Favor, escolhar uma letra') ; chutar_letra()

def ganhou():

    if all(elem in lista_acertos for elem in lista_letras_da_palavra):
    
        print('''\n
                                                   ██╗░░░██╗░█████╗░░█████╗░███████╗  ░██████╗░░█████╗░███╗░░██╗██╗░░██╗░█████╗░██╗░░░██╗
                                                   ██║░░░██║██╔══██╗██╔══██╗██╔════╝  ██╔════╝░██╔══██╗████╗░██║██║░░██║██╔══██╗██║░░░██║
                                                   ╚██╗░██╔╝██║░░██║██║░░╚═╝█████╗░░  ██║░░██╗░███████║██╔██╗██║███████║██║░░██║██║░░░██║
                                                   ░╚████╔╝░██║░░██║██║░░██╗██╔══╝░░  ██║░░╚██╗██╔══██║██║╚████║██╔══██║██║░░██║██║░░░██║
                                                   ░░╚██╔╝░░╚█████╔╝╚█████╔╝███████╗  ╚██████╔╝██║░░██║██║░╚███║██║░░██║╚█████╔╝╚██████╔╝
                                                   ░░░╚═╝░░░░╚════╝░░╚════╝░╚══════╝  ░╚═════╝░╚═╝░░╚═╝╚═╝░░╚══╝╚═╝░░╚═╝░╚════╝░░╚═════╝░\n''')
        imprime_forca()
        sys.exit()

def perdeu():
    if len(lista_erros) == 6:
        print('''\n
                                                    ██╗░░░██╗░█████╗░░█████╗░███████╗  ██████╗░███████╗██████╗░██████╗░███████╗██╗░░░██╗
                                                    ██║░░░██║██╔══██╗██╔══██╗██╔════╝  ██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██║░░░██║
                                                    ╚██╗░██╔╝██║░░██║██║░░╚═╝█████╗░░  ██████╔╝█████╗░░██████╔╝██║░░██║█████╗░░██║░░░██║
                                                    ░╚████╔╝░██║░░██║██║░░██╗██╔══╝░░  ██╔═══╝░██╔══╝░░██╔══██╗██║░░██║██╔══╝░░██║░░░██║
                                                    ░░╚██╔╝░░╚█████╔╝╚█████╔╝███████╗  ██║░░░░░███████╗██║░░██║██████╔╝███████╗╚██████╔╝
                                                    ░░░╚═╝░░░░╚════╝░░╚════╝░╚══════╝  ╚═╝░░░░░╚══════╝╚═╝░░╚═╝╚═════╝░╚══════╝░╚═════╝░\n''')
        imprime_forca()
        sys.exit()

x = 0

while x == 0:
    chutar_letra()
