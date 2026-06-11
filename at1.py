# Relatório de Vendas de uma Equipe

qtd_vendedores = int(input("Quantos vendedores fazem parte da equipe? "))
qtd_dias = int(input("Quantos dias serão analisados? "))

total_equipe = 0
maior_venda_dia = 0
melhor_vendedor = ""
maior_total_vendas = 0

for vendedor in range(qtd_vendedores):
    print(f"\n=== Vendedor {vendedor + 1} ===")

    nome = input("Nome do vendedor: ")

    total_vendido = 0
    dias_folga = 0

    for dia in range(qtd_dias):
        venda = float(input(f"Valor vendido no dia {dia + 1}: R$ "))

        if venda == 0:
            dias_folga += 1

        elif venda < 0:
            print("Valor inválido! Venda ignorada.")

        else:
            total_vendido += venda

            if venda > maior_venda_dia:
                maior_venda_dia = venda

    media_diaria = total_vendido / qtd_dias

    print("\n--- Resumo do Vendedor ---")
    print("Nome:", nome)
    print(f"Total vendido: R$ {total_vendido:.2f}")
    print(f"Média diária: R$ {media_diaria:.2f}")
    print("Dias de folga:", dias_folga)

    total_equipe += total_vendido

    if total_vendido > maior_total_vendas:
        maior_total_vendas = total_vendido
        melhor_vendedor = nome

print("\n===== RELATÓRIO GERAL =====")
print(f"Total vendido pela equipe: R$ {total_equipe:.2f}")
print(f"Vendedor que mais vendeu: {melhor_vendedor}")
print(f"Maior venda registrada em um único dia: R$ {maior_venda_dia:.2f}")