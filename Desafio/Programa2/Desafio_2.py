import json

class Produto:
    def __init__(self, descricao, codigo, estoque):
        self.descricao = descricao
        self.codigo = codigo
        self.estoque = estoque
    
    def movimentar_estoque(self, quantidade):
        self.estoque += quantidade
        return self.estoque


class MovimentacaoEstoque:
    contador_id = 1

    def __init__(self, quantidade, descricao, tipo):
        self.id = MovimentacaoEstoque.contador_id
        MovimentacaoEstoque.contador_id += 1

        self.quantidade = quantidade
        self.descricao = descricao  # descrição da movimentação
        self.tipo = tipo  # entrada ou saída


class Centro_controle:
    def __init__(self, produtos):
        self.produtos = produtos
        self.movimentacoes = []

    @staticmethod
    def lendo_json(arquivo):
        with open(arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        produtos = []
        for item in dados["estoque"]:
            produtos.append(
                Produto(
                    descricao=item["descricaoProduto"],
                    codigo=item["codigoProduto"],
                    estoque=item["estoque"]
                )
            )
        return Centro_controle(produtos)

    def registrar_movimentacao(self, codigo, quantidade, descricao, tipo):
        produto = None

        # procurar produto
        for p in self.produtos:
            if p.codigo == codigo:
                produto = p
                break

        if produto is None:
            print("Produto não encontrado!")
            return None, None

        # atualiza estoque
        if tipo == "entrada":
            novo_estoque = produto.movimentar_estoque(quantidade)
        elif tipo == "saida":
            novo_estoque = produto.movimentar_estoque(-quantidade)
        else:
            print("Tipo inválido! Use entrada/saida")
            return None, None

        # registra movimentação
        mov = MovimentacaoEstoque(quantidade, descricao, tipo)
        self.movimentacoes.append(mov)

        return mov, novo_estoque


# Chamando as classes e métodos criados

estoque = Centro_controle.lendo_json("_estoque.json")

print("\n--- Movimentação 1 ---")
mov, novo_estoque = estoque.registrar_movimentacao(
    codigo=101,
    quantidade=50,
    descricao="Entrada de canetas",
    tipo="entrada"
)
print(f"Mov ID: {mov.id}, Produto 101 agora tem estoque: {novo_estoque}")

print("\n--- Movimentação 2 ---")
mov, novo_estoque = estoque.registrar_movimentacao(
    codigo=103,
    quantidade=30,
    descricao="Saída para venda",
    tipo="saida"
)
print(f"Mov ID: {mov.id}, Produto 103 agora tem estoque: {novo_estoque}")
