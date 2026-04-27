class TabelaHash:
    def __init__(self,tamanho = 800):
        self.tamanho = tamanho
        self.contador = 0
        self.espaço = [[] for i in range(tamanho)]
   
    def _hash(self,id):
        return id % self.tamanho
    
    def adicionar(self,item):
        indice = self._hash(item["id"])
        local = self.espaço[indice]
        for valor in local:
            if valor["id"] == item["id"]:
                return
        if local:
            self.contador += 1 
        local.append(item)
   
    def colisao(self):
        return self.contador
   
    def busca(self,id):
        indice = self._hash(id)
        local = self.espaço[indice]
        for valor in local:
            if valor["id"] == id:
                return valor
        return None
   
    def remove(self,id):
        indice = self._hash(id)
        local = self.espaço[indice]
        for chave, valor in enumerate(local):
            if valor["id"] == id:
                local.pop(chave)
                return valor
        return None
   
    def __str__(self):
        string='QUANTIDADE DE COLISOES:' + str(self.contador)+'\n\n'
        for i in range(self.tamanho):
            string += str(i) + ': ' + str(self.espaço[i]) + '\n'
        return string
