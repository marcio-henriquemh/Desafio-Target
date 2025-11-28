import json
'''
        O que é classe? Objeto

        Uma classe pode ser definida como um modelo de abstração do mundo real, onde possuem seus objetos
        que por sua vez tem ações, caracteristicas, que todos terão.

        é possivel que cada classe possa possuir um conjunto de objetos com comportamento diferentes

        Exemplo: classe carro

        Possui objetos como marca,cor, chassi
        possui comportamentos ou açoes, como frear, acelecar etc
'''
class Venda:
    
    def __init__(self, vendedor, valor):
        self.vendedor = vendedor
        self.valor = valor

    def calcular_comissao(self):
        if self.valor < 100:
            return 0
        elif self.valor < 500:
            return self.valor * 0.01    # 1%
        else:
            return self.valor * 0.05    # 5%

class RelatorioVendas:
    def __init__(self, vendas):
        self.vendas = vendas

    def carregar_json(arquivo):
        with open(arquivo, 'r', encoding="utf-8") as f:
            dados = json.load(f)

        vendas = []
        for item in dados["vendas"]:
            vendas.append(Venda(item["vendedor"], item["valor"]))

        return RelatorioVendas(vendas)

    def calcular_comissoes(self):
        comissoes = {}

        for venda in self.vendas:
            comissao = venda.calcular_comissao()
            vendedor = venda.vendedor

            if vendedor not in comissoes:
                comissoes[vendedor] = 0

            comissoes[vendedor] += comissao

        return comissoes


#chamando as classes e métodos criados
relatorio = RelatorioVendas.carregar_json("_vendas.json")
resultado = relatorio.calcular_comissoes()

print("\nCOMISSÕES POR VENDEDOR:\n")
for vendedor, total in resultado.items():
    print(f"{vendedor}: R$ {total:.2f}")
