# Projetos Python - JSON e Cálculos

Este repositório contém três programas Python para manipulação de dados e cálculos financeiros:

1. **Cálculo de comissão de vendedores** a partir de um arquivo JSON.  
2. **Controle de movimentação de estoque** de produtos, registrando entradas e saídas.  
3. **Cálculo de juros por atraso** considerando multa de 2,5% ao dia.

---

## Pré-requisitos

- Python 3.8 ou superior
- Bibliotecas padrão:
  - `json`  
  - `datetime`  

> Não é necessário instalar bibliotecas externas. Todas são nativas do Python.

---

## 1. Cálculo de comissão de vendas

### Descrição

Calcula a comissão de cada vendedor de acordo com a regra:

- Vendas abaixo de R$100,00 → sem comissão  
- Vendas entre R$100,00 e R$499,99 → 1%  
- Vendas a partir de R$500,00 → 5%  

Os dados são lidos de um arquivo JSON com a seguinte estrutura:

```json
{
  "vendas": [
    { "vendedor": "João Silva", "valor": 1200.50 },
    ...
  ]
}
