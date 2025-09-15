# Operadores aritimeticos
adicao = 10 + 10
print ('Adicao: ', adicao)
subtracao = 15 - 5 
print ('Subtracao: ', subtracao)
multiplicacao = 5 * 5 
print ('Multiplicacao: ', multiplicacao)
divisao = 10 / 2
print ('Divisao: ', divisao)             # essa divisao sempre mostrara numero apos a virgula
divisao_int = 10 // 2
print ('Divisao Inteira: ', divisao_int) # essa divisao mostrara o numero inteiro, sem casa decimal 
exponenciacao = 2 ** 10
print ('Exponenciacao: ', exponenciacao) # faz um numero elevado a outro 
modulo = 25 % 5
print ('Modulo: ', modulo)               # usado para descobrir o resto  da divisao 
print('------------------------------------')

# Concatenacao e repeticao  
concatenacao = 'a' + 'b' + 'c' + str(48)
print ('Concatenacao: ', concatenacao)
repeticao = 'h' * 10
print ('Repeticao: ', repeticao)
print('------------------------------------')

# Exercicio de calculo de IMC 
nome   = 'Herom'
altura = 1.76
peso   = 82.5
imc    = peso // (altura * altura)
# f-strings => uma das formas de usar formatacao de texto entre conchetes, usando o 'f' 
linha_1 = f'O {nome} tem {altura} de altura, '
linha_2 = f'pesa {peso:.2f} e seu IMC e de: {imc}'
print (linha_1)
print (linha_2)
print('------------------------------------')

# format () => outra forma de usar formatacao de texto 
a = 'Herom'
b = 'e Soso'
c = 'se amam'
string = '{nome1} {nome2} {texto}'
formato = string.format(nome1 = a, nome2 = b, texto = c)
print (formato)
print('------------------------------------')

# Usando a funcao INPUT 
num_1 = input ('Digite um numero: ')    # Pedindo ao usuario para digitar um numero
num_2 = input ('Digite outro numero: ') # Pedindo ao usuario para digitar outro numero
int_numero1 = int(num_1) # Convertendo a variavel 'num_1' pra inteiro para conseguir fazer a soma dos  dois numeros 
int_numero2 = int(num_2) # Convertendo a variavel 'num_2' pra inteiro para conseguir fazer a soma dos  dois numeros 
print (f'A soma dos dois numeros e de: {int_numero1 + int_numero2}')
print('------------------------------------')

# Utilizando IF, ELIF, ELSE.
# IF => SE     ELIF => SE NAO SE    ELSE => SE NAO 
entrada = input('Voce deseja  entrar ou sair do sistema? ')
if entrada == 'entrar':
    print ('Voce entrou no sistema!')
elif entrada == 'sair':
    print ('Voce saiu do sistema!')
else:
    print ('Voce nao digitou nem entrar nem sair!')
print('------------------------------------')

# Exercicio de IF, ELIF, ELSE e comparacao
numero1 = input ('Digite um numero: ')
numero2 = input ('Digite outro numero: ')
int_num1 = int(numero1)
int_num2 = int(numero2)
if int_num1 > int_num2:
    print (f'O primeiro numero {int_num1} e maior que o segundo numero {int_num2}') 
elif int_num2 > int_num1:
    print (f'O segundo numero  {int_num2} e maior que o primeiro numero {int_num1}') 
else:
    print (f'Os numeros sao iguais!')    
print('------------------------------------')

# Exercicio de AND utilizando IF, ELIF e ELSE, para entrar no sistema 
dados = input('Voce deseja [E]ntrar ou [S]air? ')           # Perguntando pro usuario com o INPUT
senha = input('Digite sua senha: ')
senha_ok = 101010                                           # Senha do usuario qualquer senha diferente dessa, nao ira entrar no sistema   
if dados == ('E' or entrada == 'e') and senha == senha_ok:  # Se a variavel dados for igual a 'E' ou 'e' ele vai adiante e vai pedir a senha 
    print ('Voce entrou no sistema!')                       # e se a senha for igual a senha_ok, ele entra
elif dados == 'S' or dados == 's':    # Se a variavel dados for igual a 'S' ou 's' ele sai do sistema
    print ('Voce saiu do sistema!')
else:
    print ('Digite E para entrar ou S para sair!')
print('------------------------------------')