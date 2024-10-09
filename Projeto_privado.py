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
                        if isinstance(lineElem, int) and lineElem<=1 and lineElem>=-1:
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
    if isinstance(posic, int) and posic>0:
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
    #for a in tabul:
    #    i=0
    #    for b in a:
    #        i+=1
    #        if i==(posic%obtem_dimensao(tabul)[0]):
                #Divide a posição pelo nº de linhas
                #Assim temos a posição na linha, que é o número da coluna
    #            for i in
    col = ()
    nColuna = posic%obtem_dimensao(tabul)[1]
    #Divide a posição pelo nº de linhas
    #Assim temos a posição na linha, que é o número da coluna
    for i in range(nColuna, (obtem_dimensao(tabul)[0]*obtem_dimensao(tabul)[1])+1, obtem_dimensao(tabul)[1]):
        #Posição na coluna = posição do 1º elem na coluna + (dimensão da coluna * nº da linha)
        col += (i, )
    return col

def obtem_linha(tabul, posic):
    