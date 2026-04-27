from gerador import gerar_dados
from listaSilplismenteEncadeada import ListaSimples
from listaDuplamenteEncadeada import ListaDupla
from pilha import Pilha
from fila import Fila
from hash import TabelaHash
import time

base = gerar_dados("202513206")
dados = base["dados"]
tema = base["tema"]

print("Tema:", base["tema"])
print("Quantidade:", base["quantidade"])
print("Exemplo de registro:", base["dados"][0])

listasimples = ListaSimples()
ldupla = ListaDupla()
pilha = Pilha()
fila = Fila()
_hash = TabelaHash()
L = []


StartLS = time.time()
for i in range(1000):
    listasimples.insereInicio(base["dados"][i])
endLS = time.time()

StartLSnat = time.time()
for i in range(1000):
    L.append(base["dados"][i])
endLSnat = time.time()

StartLD = time.time()
for i in range(1000):
    ldupla.insereInicio(base["dados"][i])
endLD = time.time()

StartP = time.time()
for i in range(1000):
    pilha.empilha(base["dados"][i])
endP = time.time()

StartF = time.time()
for i in range(1000):
    fila.enfilera(base["dados"][i])
endF = time.time()

inserefimLS = ListaSimples()
insereFimLD= ListaDupla()

StartLSfim =time.time()
for i in range(1000):
    inserefimLS.insereFim(base["dados"][i])
endLSfim = time.time()

StartLDfim = time.time()
for i in range(1000):
    insereFimLD.insereFim(base["dados"][i])
endLDfim = time.time()

print(listasimples)
print(ldupla)
print(pilha)
print(fila)
 

StartLSbusca = time.time()
for i in range(1000):
    listasimples.procuraId(base["dados"][i]["id"])
endLSbusca = time.time()

StartLDbusca = time.time()
for i in range(1000):
    ldupla.procuraId(base["dados"][i]["id"])
endLDbusca = time.time()

StartPbusca = time.time()
for i in range(1000):
    pilha.buscaID(base["dados"][i]["id"])
endPbusca = time.time()

StartFbusca = time.time()
for i in range(1000):
    fila.buscaID(base["dados"][i]["id"])
endFbusca = time.time()

StartLnatbusca = time.time()
for i in range(1000):
    id_procurado = base["dados"][i]["id"]
    for item in L:
        if item["id"] == id_procurado:
            break
endLnatbusca = time.time()


removeLS = ListaSimples()
removeLD = ListaDupla()
removeP = Pilha()
removeF = Fila()
Lremove =[]


for i in range(1000):
    removeLS.insereInicio(base["dados"][i])
for i in range(1000):
    Lremove.append(base["dados"][i])
for i in range(1000):
    removeLD.insereInicio(base["dados"][i])
for i in range(1000):
    removeP.empilha(base["dados"][i])
for i in range(1000):
    removeF.enfilera(base["dados"][i])


StartLSremo = time.time()
for i in range(1000):
    removeLS.removeID(base["dados"][i]["id"])
endLSremo = time.time()

StartLSnatremo = time.time()
for i in range(1000):
    id_procurado = base["dados"][i]["id"]
    for item in Lremove:
        if item["id"] == id_procurado:
            Lremove.remove(item)
            break
endLSnatremo = time.time()

StartLDremo = time.time()
for i in range(1000):
    removeLD.removeID(base["dados"][i]["id"])
endLDremo = time.time()

StartPremo = time.time()
for i in range(1000):
    removeP.desempilha()
endPremo = time.time()

StartFremo = time.time()
for i in range(1000):
    removeF.desenfilera()
endFremo = time.time()

print(removeF)
print(removeLD)
print(removeLS)
print(removeP)

starthash = time.time()
for i in range(1000):
    _hash.adicionar(base["dados"][i])
endhash = time.time()

Startbuscahash = time.time()
for i in range(1000):
    _hash.busca(base["dados"][i]["id"])
endbuscahash = time.time()

print("------------------------HASH--------------------------")
print(_hash)

remohash= time.time()
for i in range(1000):
    _hash.remove(base["dados"][i]["id"])
endremohash = time.time()


print("\n-----------------INSERE LISTA SIMPLES-----------------")
print("Nativa do python: ", endLSnat-StartLSnat)
print("Lista simplesmente encadeada no inicio: ", endLS-StartLS)
print("Lista simplesmente encadeada no fim: ", endLSfim-StartLSfim)

print("\n---------------INSERE DUPLAMENTE ENCADEADA-----------------")
print("Nativa do python: ", endLSnat-StartLSnat)
print("Lista duplamente encadeada: ", endLD-StartLD)
print("Lista duplamente encadeada no fim: ", endLDfim-StartLDfim)

print("\n-----------------INSERE Pilha-----------------")
print("Pilha: ", endP-StartP)

print("\n-----------------INSERE FILA-----------------")
print("Fila: ", endF-StartF)

print("\n-----------------Remoção LISTA SIMPLES-----------------")
print("Nativa do python: ", endLSnatremo-StartLSnatremo)
print("Lista simplesmente encadeada: ", endLSremo-StartLSremo)

print("\n---------------Remoção DUPLAMENTE ENCADEADA-----------------")
print("Nativa do python: ", endLSnatremo-StartLSnatremo)
print("Lista duplamente encadeada: ", endLDremo-StartLDremo)

print("\n-----------------Remoção Pilha-----------------")
print("Pilha: ", endPremo-StartPremo)

print("\n-----------------Remoção FILA-----------------")
print("Fila: ", endFremo-StartFremo)

print("\n-----------------BUSCA -----------------")
print("Busca na lista nativa do Python: ", endLnatbusca - StartLnatbusca)
print("Lista simplesmente encadeada: ", endLSbusca-StartLSbusca)
print("Lista duplamente encadeada: ", endLDbusca-StartLDbusca)
print("Pilha: ", endPbusca-StartPbusca)
print("Fila: ", endFbusca-StartFbusca)

print("\n----------------- hash -----------------")
print("Busca com hash: ", endbuscahash-Startbuscahash)
print("Remoção com hash: ", endremohash-remohash)
print("Adicionar com hash: ", endhash-starthash)
