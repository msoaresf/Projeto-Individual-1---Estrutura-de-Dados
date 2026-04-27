
class Nodo_Lista:
    def __init__(self,info):
        self.prox = None
        self.info = info
    def __str__(self):
        return str(self.info)


class ListaSimples:
    def __init__(self):
        self.prim = None
        self.tamanho = 0
    def estaVazia(self):
        return self.prim == None 
         
    def procuraId(self,id):
        nodo = self.prim
        anterior = None
        while nodo != None:
            if nodo.info["id"] == id:
                return nodo,anterior
            anterior = nodo
            nodo= nodo.prox
        return None, None
    def insereInicio(self, info):
        novoNodo = Nodo_Lista(info)
        novoNodo.prox = self.prim
        self.prim = novoNodo
        self.tamanho += 1
 
    def insereFim(self, info):
        nodo = self.prim 
        if not self.estaVazia():
            novoNodo = Nodo_Lista(info)
            while nodo.prox != None:
                nodo = nodo.prox
            nodo.prox = novoNodo
            self.tamanho+=1
        else:
            self.insereInicio(info)
    
    def removeID(self, id):
        nodo, ant = self.procuraId(id)
        if nodo != None:
            if ant == None:
                self.prim = nodo.prox
                nodo.prox = None
            else:
                ant.prox = nodo.prox
                nodo.prox = None
            self.tamanho -= 1
        else:
            return False
    def __str__(self):
        string = 'Lista simplesmente encadeada: '
        nodo = self.prim
        while nodo != None:
            string += str(nodo)
            string +='\n' 
            nodo =  nodo.prox
        return string            
                