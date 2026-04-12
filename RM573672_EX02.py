preco = float(input("Digite o preço do carro: "))
preco_avista = preco - preco * 0.2
print(f"O preço final á vista com desconto 20% é: {f"{preco_avista:.2f}".replace(".", ",")}")
for parcela in range(6, 61, 6):
    if parcela == 6:
        acrescimo = 0.03
    elif parcela == 12:
        acrescimo = 0.06
    elif parcela == 18:
        acrescimo = 0.09
    elif parcela == 24:
        acrescimo = 0.12
    elif parcela == 30:
        acrescimo = 0.15
    elif parcela == 36:
        acrescimo = 0.18
    elif parcela == 42:
       acrescimo = 0.21
    elif parcela == 48:
       acrescimo = 0.24
    elif parcela == 54:
       acrescimo = 0.27
    elif parcela == 60:
       acrescimo = 0.30
    preco_parcelado = preco * (1 + acrescimo)
    valor_parcela = preco_parcelado / parcela
    print(f'O preço final parcelado em {parcela} X é de R$ {f"{preco_parcelado:.2f}".replace(".", ",")} com parcelas de R$ {f"{valor_parcela:.2f}".replace(".", ",")}')