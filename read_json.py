import json

fileInput = input("")

def isNonJSON():
    if fileInput.endswith(".json"):
        pass
    else:
        raise NameError
    
def isEmpty():
    if len(content) == 0:
        raise TypeError
    else:
        pass

try:
    file = open(fileInput, "rt", encoding='utf-8')
    isNonJSON()

    content = file.read().strip()
    isEmpty()
    data = json.loads(content)

    print(data)
    file.close()

except FileNotFoundError:
    print("Erro: Ficheiro Não Encontrado!")
    exit()

except NameError:
    print("Erro: Ficheiro Não Contém JSON Válido!")
    exit()

except TypeError:
    print("Erro: Ficheiro Vazio!")
    exit()

except json.decoder.JSONDecodeError:
    print("Erro: Campos Obrigatórios em Falta!")
    exit()

finally:
    print("Processo Concluído!")