from datetime import datetime

def calcular_juros(valor, data_vencimento):
    # converte string para data
    data_venc = datetime.strptime(data_vencimento, "%d/%m/%Y")
    hoje = datetime.now()
    
    # calcula atraso em dias
    dias_atraso = (hoje - data_venc).days

    if dias_atraso <= 0:
        return 0, valor  # sem juros

    # multa de 2,5% ao dia = 0.025
    multa_por_dia = 0.025

    juros = valor * multa_por_dia * dias_atraso
    valor_final = valor + juros

    return juros, valor_final


# Entrada do usuário
valor = float(input("Digite o valor da conta: R$ "))
data = input("Digite a data de vencimento (dd/mm/aaaa): ")

juros, total = calcular_juros(valor, data)

print("\n--- RESULTADO ---")
print(f"Dias em atraso: {max((datetime.now() - datetime.strptime(data, '%d/%m/%Y')).days, 0)}")
print(f"Juros: R$ {juros:.2f}")
print(f"Valor final: R$ {total:.2f}")
