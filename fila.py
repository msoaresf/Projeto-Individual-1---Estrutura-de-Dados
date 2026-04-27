class NodoFila:
    def __init__(self,info):
        self.info = info
        self.prox = None
    def __str__(self):
        return str(self.info)

class Fila:
    def __init__(self):
        self.frente = None
        self.tamanho = 0
    def estaVazia(self):
        return self.tamanho == 0 #true se estiver vazia
    def enfilera(self, info):
        nodo = NodoFila(info)   
        lugar =self.frente
        if self.estaVazia():
            self.frente = nodo
        else:
            while lugar.prox != None:
                lugar =lugar.prox
            lugar.prox = nodo
        self.tamanho+=1

    
    def buscaID(self,id):
        frente = self.frente
        while frente != None:
            if frente.info["id"]==id:
                return frente 
            frente = frente.prox
        return None
    
    def desenfilera(self):
        frente = self.frente
        if self.estaVazia():
            return None
        else:
            self.frente = frente.prox
            frente.prox = None
            self.tamanho-=1
            return frente
    def __str__(self):
        string = 'Fila: '
        frente = self.frente
        while frente != None:
            string += str(frente) +'\n'
            frente = frente.prox
        return string
        
