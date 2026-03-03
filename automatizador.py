#PASSO 1: entrar no sistema
#PASSO 2 fazer login
#PASSO 3 abrir a base d dados
#PASSO 4 cadastrar 1 produto
#PASSO 5 repetir o passo 4 ate acabar a base d dados

#importa biblioteca para python usar teclado e mouse
import pyautogui
#importa biblioteca de tempo
import time
#importa o pandas p mexer c a tabela
import pandas

#variaveis
link='https://dlp.hashtagtreinamentos.com/python/intensivao/login'

#DEFINIÇOES
#define o delay do autogui pra meio segundo
pyautogui.PAUSE = 1
#PASSO3
#define a tabela de arquivos q o pandas vai usar (tem q estar na raiz ou com o caminho completo)
tabela = pandas.read_csv('produtos.csv')


#PASSO 1
#abre o brave
pyautogui.press('win') #abre o menu iniciar
pyautogui.write('brave') #escre o nome do navegador
pyautogui.press('enter') #press enter
time.sleep(2) #espera 2 segundos
pyautogui.write(link) #escreve o link do site
time.sleep(2) #espera mais 2 segundos
pyautogui.press('enter') #enter

#PASSO 2
pyautogui.click(459, 364) #clica na area do login
pyautogui.write('usuario')  #escreve o usuario
pyautogui.press('tab') #pula p area d senha
pyautogui.write('senha')  #escreve a senha
pyautogui.press('enter') #entra

#--------------------------------------
# pra ver onde esta o X e Y do mouse  
# while True:                         
#      time.sleep(0.3)                 
#      print(pyautogui.position())     
#--------------------------------------

#PASSO 4
for linha in tabela.index:
    pyautogui.click(471, 258) #clica na primeira caixa d texto (codigo)
    codigo= (tabela.loc[linha, "codigo"]) #define a variavel codigo com uma str (pyautogui n le numero, so str) pegando na tabela a linha "linha" e a coluna "codigo"
    pyautogui.write(codigo) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha

    marca= str(tabela.loc[linha, "marca"]) #define a variavel marca
    pyautogui.write(marca) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha
    
    tipo= str(tabela.loc[linha, "tipo"]) #define a variavel tipo
    pyautogui.write(tipo) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha
    
    categoria= str(tabela.loc[linha, "categoria"]) #define a variavel categoria
    pyautogui.write(categoria) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha
    
    preco= str(tabela.loc[linha, "preco_unitario"]) #define a variavel preco
    pyautogui.write(preco) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha

    custo= str(tabela.loc[linha, "custo"]) #define a variavel custo
    pyautogui.write(custo) #escreve na caixa d texto o conteudo pego da tabela
    pyautogui.press('tab') #passa p proxima linha
    
    obs= str(tabela.loc[linha, "obs"]) #define a variavel obs
    if obs != ('nan' or 'NaN'): #se a obs nao for um NaN p n poluir o txt
        pyautogui.write(obs) #escreve na caixa d texto o conteudo pego da tabela
        pyautogui.press('tab') #passa p proxima linha

    pyautogui.press('enter') #envia
    
    pyautogui.scroll(5000) #roda a roletinha do mouse p kct ate chegar no topo da tela, pode substituir por pyautogui.press('home') q ja joga automaticamente p la


