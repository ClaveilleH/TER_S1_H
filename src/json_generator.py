import json

def dicoToStr (dico) :
    strDico = {}
    for key, value in dico.items() :
        strDico[str(key)] = str(value)
    return strDico

def ajoutJson (key, value, dicoJson) :
    if type(value) is dict :
        value = dicoToStr(value)
    dicoJson[str(key)]= value

