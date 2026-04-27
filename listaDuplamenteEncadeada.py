import time

class Nodo_Lista:
    def __init__(self,info):
        self.prox = None
        self.info = info
        self.ant = None
    def __str__(self):
        return str(self.info)


class ListaDupla:
    def __init__(self):
        self.prim = None
        self.tamanho = 0

    def estaVazia(self):
        return self.prim == None 
         
    def procuraId(self,id):
        nodo = self.prim
        while nodo != None:
            if nodo.info["id"] == id:
                return nodo
            nodo= nodo.prox
        return None
    
    def insereInicio(self, info):
        novoNodo = Nodo_Lista(info)
        if not self.estaVazia():
            novoNodo.prox = self.prim
            self.prim.ant = novoNodo
            self.prim = novoNodo
        else:
            self.prim = novoNodo
        self.tamanho += 1
 
    def insereFim(self, info):
        nodo = self.prim 
        if not self.estaVazia():
            novoNodo = Nodo_Lista(info)
            while nodo.prox != None:
                nodo = nodo.prox
            novoNodo.ant = nodo    
            nodo.prox = novoNodo
            self.tamanho+=1
        else:
            self.insereInicio(info)
    
    def removeID(self, id):
        nodo = self.procuraId(id)
        if nodo != None:
            if nodo.prox == None and nodo.ant == None:
               self.prim = None 
            elif nodo.prox == None:
                nodo.ant.prox = None
                nodo.ant = None
            elif nodo.ant == None:
                self.prim = nodo.prox
                nodo.prox.ant = None
                nodo.prox= None
            else:
                nodo.ant.prox = nodo.prox
                nodo.prox.ant = nodo.ant
                nodo.prox = None
                nodo.ant = None
            self.tamanho -= 1
        else:
            return False
    def __str__(self):
        string = 'Lista duplamente encadeada: '
        nodo = self.prim
        while nodo != None:
            string += str(nodo)
            string +='\n' 
            nodo =  nodo.prox
        return string            
                