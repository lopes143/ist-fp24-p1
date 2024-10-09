# This is the Python script for your project

def eh_tabuleiro(arg):
    """
    FAZER DOCSTRINGS
    """
    if isinstance(arg,tuple) and len(arg)>=2 and len(arg)<=100:
        # O tuplo mãe é um tabuleiro
        for argLine in arg:
            if isinstance(argLine, tuple):
                # É composto por subtuplos
                if len(argLine)==len(arg[0]):
                    # Cada subtuplo tem o msm nº de elemts do 1º subtuplo
                    for lineElem in argLine:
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