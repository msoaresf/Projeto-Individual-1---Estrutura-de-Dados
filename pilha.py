class NodoPilha:
    def __init__(self,info):
        self.info = info
        self.prox = None
    def __str__(self):
        return str(self.info)

class Pilha:
    def __init__(self):
        self.topo = None
        self.tamanho = 0
    def estaVazia(self):
        return self.tamanho == 0 #true se estiver vazia
    def empilha(self, info):
        nodo = NodoPilha(info)
        nodo.prox = self.topo    
        self.topo = nodo
        self.tamanho += 1

    def buscaID(self,id):
        topo = self.topo
        while topo != None:
            if topo.info["id"]==id:
                return topo 
            topo = topo.prox
        return None
    
    def desempilha(self):
        topo = self.topo
        if self.estaVazia():
            return None
        else: 
            self.topo = topo.prox
            topo.prox = None
            self.tamanho-=1
            return topo
    def __str__(self):
        string = 'Pilha: '
        topo = self.topo
        while topo != None:
            string += str(topo) +'\n' + 'proximo'+ '\n'
            topo = topo.prox
        return string
        
