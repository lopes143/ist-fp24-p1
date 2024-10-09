# This is the Python script for your project

def eh_tabuleiro(tabul):
    """
    FAZER DOCSTRINGS
    """
    if isinstance(tabul,tuple) and len(tabul)>=2 and len(tabul)<=100:
        # O tuplo mãe é um tabuleiro
        for tabulLine in tabul:
            if isinstance(tabulLine, tuple):
                # É composto por subtuplos
                if len(tabulLine)==len(tabul[0]):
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

def eh_posicao(posic):
    """
    FAZER DOCSTRINGS
    """
    if type(posic)==int and posic>0:
        return True
    else:
        return False

def obtem_dimensao(tabul):
    """
    FAZER DOCSTRINGS
    """
    nLinhas = len(tabul)
    nColunas = len(tabul[0])
    return (nLinhas, nColunas)

def obtem_valor(tabul, posic):
    """
    FAZER DOCSTRINGS
    """
    i = 0
    for a in tabul:
        for b in a:
            i+=1
            #Quando vai lendo os argumentos, o i vai aumentando progressivamente
            #Assim o i corresponde à posição no número atualmente lido pelo for
            if i==posic:
                return b
    
def obtem_coluna(tabul, posic):
    """
    FAZER DOCSTRINGS
    """
    col = ()
    nColuna = posic%obtem_dimensao(tabul)[1]
    #Divide a posição pelo nº de linhas
    #Assim temos a ordem de posição na linha, que é o número da coluna
    for i in range(nColuna, (obtem_dimensao(tabul)[0]*obtem_dimensao(tabul)[1])+1, obtem_dimensao(tabul)[1]):
        #Posição na coluna = posição do 1º elem na coluna + (dimensão da coluna * nº da linha)
        if i!=0:
            #Se a entrada da linha for a última, um zero vai ser adicionado, mas não pode
            col += (i, )
    return col

def obtem_linha(tabul, posic):
    """
    FAZER DOCSTRINGS
    """
    lin = ()
    nLinha = ((posic-1)//obtem_dimensao(tabul)[1])+1
    # O nº da linha começa no 1
    firstLineValue = (nLinha-1)*(obtem_dimensao(tabul)[1])+1
    # Aqui o valor da linha tem de começar no 0
    # Expressão: 4(l-1)+1
    for i in range(firstLineValue, firstLineValue+obtem_dimensao(tabul)[1]):
        lin+= (i, )
    return lin

def obtem_diagonais(tabul, posic):
    """
    FAZER DOCSTRINGS
    """
    diag1 = []
    diag2 = []
    for i in range(posic, (obtem_dimensao(tabul)[0]*obtem_dimensao(tabul)[1])+1, obtem_dimensao(tabul)[1]+1):
        #Diagonal principal à frente de pos
        diag1.append(i)
        if i==obtem_linha(tabul, i)[-1] or i==obtem_coluna(tabul, i)[-1]:
            #Se chegar ao extremo da coluna ou da linha
            break

    for i in range(posic, 0, -(obtem_dimensao(tabul)[1]+1)):
        #Diagonal principal atrás de pos
        diag1.append(i)
        if i==obtem_linha(tabul, i)[0] or i==obtem_coluna(tabul, i)[0]:
            break

    for i in range(posic, (obtem_dimensao(tabul)[0]*obtem_dimensao(tabul)[1])+1, obtem_dimensao(tabul)[1]-1):
        #Antidiagonal à frente de pos
        diag2.append(i)
        if i==obtem_linha(tabul, i)[0] or i==obtem_coluna(tabul, i)[-1]:
            break

    for i in range(posic, 0, -(obtem_dimensao(tabul)[1]-1)):
        #Antidiagonal atrás de pos
        diag2.append(i)
        if i==obtem_linha(tabul, i)[-1] or i==obtem_coluna(tabul, i)[0]:
            break

    diag1.remove(posic)
    diag2.remove(posic)
    #Remover a posição original que está duplicada

    diag1=sorted(diag1)
    diag2=sorted(diag2)
    diag2.reverse()
    sortDiag = ((tuple(diag1)),(tuple(diag2)))

    return sortDiag

def tabuleiro_para_str(tabul):
    """
    FAZER DOCSTRINGS
    """
    line = []
    output=[]
    for i in tabul:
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

def eh_posicao_valida(tabul, posic):
    if eh_tabuleiro(tabul) is True and eh_posicao(posic) is True:
        if eh_posicao(posic) is True:
            if posic<=(obtem_dimensao(tabul)[0]*obtem_dimensao(tabul)[1]):
                return True
            else:
                return False
        else:
            return False
    else:
        raise ValueError('argumentos invalidos')