# This is the Python script for your project

def eh_tabuleiro(tab):
    """
    Recebe um tabuleiro e retorna TRUE se o tabuleiro for válido ou FALSE se não for

    Parâmetros:
        tab (tuple): Tabuleiro a ser verificado
    Ouptut:
        output (bool): TRUE se for válido e FALSE se não o for
    """
    if isinstance(tab,tuple) and len(tab)>=2 and len(tab)<=100:
        # O tuplo mãe é um tabuleiro
        for tabulLine in tab:
            if isinstance(tabulLine, tuple):
                # É composto por subtuplos
                if len(tabulLine)==len(tab[0]):
                    # Cada subtuplo tem o msm nº de elemts do 1º subtuplo
                    for lineElem in tabulLine:
                        if type(lineElem)==int and lineElem<=1 and lineElem>=-1:
                            # Cada posição do tabuleiro é válida
                            output=True
                        else:
                            return False
                else:
                    return False
            else:
                return False
    else:
        return False
    return output

def eh_posicao(pos):
    """
    Recebe uma posição e retorna TRUE se for válida ou FALSE se não for

    Parâmetros:
        pos (int): Posição a ser verificada
    Ouptut:
        boolean: TRUE se for válida e FALSE se não for
    """
    if type(pos)==int and pos>0 and pos<=(100*100):
        return True
    else:
        return False

def obtem_dimensao(tab):
    """
    Recebe um tabuleiro e retorna um tuplo com o nº de linhas e de colunas

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado

    Ouptut:
        tuple: 
            nLinhas: número de linhas
            nColunas: número de colunas
    """
    nLinhas = len(tab)
    nColunas = len(tab[0])
    return (nLinhas, nColunas)

def obtem_valor(tab, pos):
    """
    Recebe um tabuleiro e uma posição e retorna o valor contido nessa posição

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
        pos (int): Posição a ser verificada
    Ouptut:
        b (int): Valor da posição verificada
    """
    i = 0
    for a in tab:
        for b in a:
            i+=1
            #Quando vai lendo os argumentos, o i vai aumentando progressivamente
            #Assim o i corresponde à posição no número atualmente lido pelo for
            if i==pos:
                return b
    
def obtem_coluna(tab, pos):
    """
    Recebe um tabuleiro e uma posição e retorna um tuplo com todas as posiçẽs da coluna em que a posição de entrada está contida

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
        pos (int): Posição a ser verificada
    Ouptut:
        col (tuple): tuplo com todas as posições da coluna (ordenada)
    """
    col = ()
    nColuna = pos%obtem_dimensao(tab)[1]
    #Divide a posição pelo nº de linhas
    #Assim temos a ordem de posição na linha, que é o número da coluna
    for i in range(nColuna, (obtem_dimensao(tab)[0]*obtem_dimensao(tab)[1])+1, obtem_dimensao(tab)[1]):
        #Posição na coluna = posição do 1º elem na coluna + (dimensão da coluna * nº da linha)
        if i!=0:
            #Se a entrada da linha for a última, um zero vai ser adicionado, mas não pode
            col += (i, )
    return col

def obtem_linha(tab, pos):
    """
    Recebe um tabuleiro e uma posição e retorna um tuplo com todas as posiçẽs da linha em que a posição de entrada está contida

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
        pos (int): Posição a ser verificada
    Ouptut:
        lin (tuple): tuplo com todas as posições da linha (ordenada)
    """
    lin = ()
    nLinha = ((pos-1)//obtem_dimensao(tab)[1])+1
    # O nº da linha começa no 1
    firstLineValue = (nLinha-1)*(obtem_dimensao(tab)[1])+1
    # Aqui o valor da linha tem de começar no 0
    # Expressão: 4(l-1)+1
    for i in range(firstLineValue, firstLineValue+obtem_dimensao(tab)[1]):
        lin+= (i, )
    return lin

def obtem_diagonais(tab, pos):
    """
    Recebe um tabuleiro e uma posição e retorna um tuplo com 2 subtpulos, sendo o 1º todas as posiçẽs da diagonal e o 2º da antidiagonal em que a posição de entrada está contida

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
        pos (int): Posição a ser verificada
    Ouptut:
        sortDiag (tuple) = ( tuple(diag1), tuple(diag2) )
            diag1 (list): Posições da diagonal ordenados do menor para o maior
            diag2 (list): Posições da antidiagonal ordenados do maior para o menor
    """
    diag1 = []
    diag2 = []
    for i in range(pos, (obtem_dimensao(tab)[0]*obtem_dimensao(tab)[1])+1, obtem_dimensao(tab)[1]+1):
        #Diagonal principal à frente de pos
        diag1.append(i)
        if i==obtem_linha(tab, i)[-1] or i==obtem_coluna(tab, i)[-1]:
            #Se chegar ao extremo da coluna ou da linha
            break

    for i in range(pos, 0, -(obtem_dimensao(tab)[1]+1)):
        #Diagonal principal atrás de pos
        diag1.append(i)
        if i==obtem_linha(tab, i)[0] or i==obtem_coluna(tab, i)[0]:
            break

    for i in range(pos, (obtem_dimensao(tab)[0]*obtem_dimensao(tab)[1])+1, obtem_dimensao(tab)[1]-1):
        #Antidiagonal à frente de pos
        diag2.append(i)
        if i==obtem_linha(tab, i)[0] or i==obtem_coluna(tab, i)[-1]:
            break

    for i in range(pos, 0, -(obtem_dimensao(tab)[1]-1)):
        #Antidiagonal atrás de pos
        diag2.append(i)
        if i==obtem_linha(tab, i)[-1] or i==obtem_coluna(tab, i)[0]:
            break

    diag1.remove(pos)
    diag2.remove(pos)
    #Remover a posição original que está duplicada

    diag1=sorted(diag1)
    diag2=sorted(diag2)
    diag2.reverse()
    sortDiag = ((tuple(diag1)),(tuple(diag2)))

    return sortDiag

def tabuleiro_para_str(tab):
    """
    Recebe um tabuleiro e retorna uma cadeia de caracteres correspondente à representação visual (representação gráfica para humanos) do tabuleiro

    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
    Ouptut:
        strOutput (str): Cadeia de caracteres com a representação visual, que inlui caracteres de escape (ex: "\\n")

    """
    line = []
    output=[]
    for i in tab:
        #Para cada linha
        for i2 in i:
            #Para cada elemento
            if i2==0:
                iconToAdd="+"
            elif i2==1:
                iconToAdd="X"
            elif i2==-1:
                iconToAdd="O"
            line.append(iconToAdd)    
            line.append("---")
        line.pop()
        #Remove o último "---" e o último
        output.append(line.copy())
        output.append(["\n"])
        line.clear()
        for i2 in i:
            line.append("|")
            line.append("   ")
        line.pop()
        output.append(line.copy())
        output.append(["\n"])
        line.clear()
    output.pop()
    output.pop()
    output.pop()
    #Remove o último "\n" e o último "|   |   | ..."
    strOutput=""
    for a in output:
        for b in a:
            #Todos os elementos do output estão em sublistas
            #Este loop concatena-os para string
            strOutput += b
    return strOutput

def eh_posicao_valida(tab, pos):
    """
    Recebe um tabuleiro e uma posição e retorna TRUE se a posição for válida para o tabuleiro recebido ou FALSE se não o for
    
    Verifica se os argumentos são válidos com as funções eh_tabuleiro e eh_posicao
    
    Dá uma exceção ValueError se os argum. de entrada não forem válidos
    
    Parâmetros:
        tab (tuple): Tabuleiro a ser analisado
        pos (int): Posição a ser verificada

    Ouptut:
        boolean: TRUE se for válida e FALSE se não o for
    """
    if eh_tabuleiro(tab) is False or eh_posicao(pos) is False:
        raise ValueError('eh_posicao_valida: argumentos invalidos')
    elif pos<=(obtem_dimensao(tab)[0]*obtem_dimensao(tab)[1]):
        return True
    else:
        return False
    
def eh_posicao_livre(tab, pos):
    """
    FAZER DOCSTRINGS
    """
    if not (eh_tabuleiro(tab)==True and eh_posicao(pos)==True):
        raise ValueError('eh_posicao_livre: argumentos invalidos')
    # posToCheck é um contador para descobrir a posição
    posToCheck=0
    for i in tab:  # Ler linha a linha do tabuleiro
        for i2 in i:  # Ler elemento a elemento da linha
            posToCheck+=1
            if posToCheck==pos:
                #Estamos a avaliar o argumento com a posição certa
                if i2==0:
                    return True
                else:
                    return False

def obtem_posicoes_livres(tab):
    """
    FAZER DOCSTRINGS
    """
    if eh_tabuleiro(tab) is False:
        raise ValueError('obtem_posicoes_livres: argumento invalido')
    position=0  #Position é um contador
    tupFreePlaces=()  #Tuplo que contém os valores das posições vazias
    for i in tab:
        for i2 in i:
            position+=1
            if i2==0:
                tupFreePlaces+=(position, )

    return tupFreePlaces

def obtem_posicoes_jogador(tab, jog):
    """
    FAZER DOCSTRINGS
    """
    if not(eh_tabuleiro(tab) is True and jog<=1 and jog>=-1):
        raise ValueError("obtem_posicoes_jogador: argumentos invalidos")
    position=0
    tupPlayer=()  # Tuplo com as posições do jogador a avaliar
    for i in tab:
        for i2 in i:
            position+=1
            if i2==jog:
                tupPlayer+=(position, )
    
    return tupPlayer

def obtem_posicoes_adjacentes(tab, pos):
    """
    FAZER DOCSTRINGS
    """
    if not(eh_tabuleiro(tab)is True and eh_posicao_valida(tab, pos) is True):
        raise ValueError("obtem_posicoes_adjacentes: argumentos invalidos")
    posicoes = ()
    if pos!=obtem_coluna(tab, pos)[0]:  #Adjacente acima
        #Não está junto à borda superior
        posicoes+=(int(pos-obtem_dimensao(tab)[1]), )
        #Ao subtrair a posição ao nº de elmentos duma linha, tem-se a posição da linha acima
    
    if pos!=obtem_coluna(tab, pos)[-1]:  #Adjacente abaixo
        #Não está junto à borda inferior
        posicoes+=(int(pos+obtem_dimensao(tab)[1]), )
        #Ao somar a posição ao nº de elmentos duma linha, tem-se a posição da linha abaixo
    
    if pos!=obtem_linha(tab, pos)[0]:  #Adjacente à esquerda
        #Não está junto à borda da esquerda
        posicoes+=(pos-1, )
        #Subtrair um valor à posição atual dá-nos a posição da esquerda
    
    if pos!=obtem_linha(tab, pos)[-1]:  #Adjacente à direita
        #Não está junto à borda da direita
        posicoes+=(pos+1, )
        #Adicionar um valor à posição atual dá-nos a posição da esquerda
    
    if pos!=obtem_coluna(tab, pos)[0] and pos!=obtem_linha(tab, pos)[0]:  #Adjacente ao canto superior esquerdo
        #Não está  no canto superior esquerdo
        posicoes+=(pos-obtem_dimensao(tab)[1]-1, )
        #Dá-nos a posição da posição à esqurda da que está por cima da posição original
        #Ou seja, o canto superior esquerdo adjacente à posição inicial

    if pos!=obtem_coluna(tab, pos)[0] and pos!=obtem_linha(tab, pos)[-1]:  #Adjacente ao canto superior direito
        posicoes+=(pos-obtem_dimensao(tab)[1]+1, )
    
    if pos!=obtem_coluna(tab, pos)[-1] and pos!=obtem_linha(tab, pos)[0]:  #Adjacente ao canto inferior esquerdo
        posicoes+=(pos+obtem_dimensao(tab)[1]-1, )

    if pos!=obtem_coluna(tab, pos)[-1] and pos!=obtem_linha(tab, pos)[-1]:  #Adjacente ao canto inferior direito
        posicoes+=(pos+obtem_dimensao(tab)[1]+1, )

    #  1   0   0   1
    # -1   1   0   1
    # -1   0   0  -1
    
    return tuple(sorted(posicoes))

def ordena_posicoes_tabuleiro(tab, pos):
    """
    FAZER DOCSTRINGS
    """
    #INCOMPLETO
