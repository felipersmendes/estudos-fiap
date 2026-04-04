print("Descontos em Viagens!")
nome = input("digite seu nome: ")
print(f"Olá, {nome}! Bem-vindo às nossas viagens com descontos especiais.")
valor_bruto = float(input("Digite o valor da viagem: R$ "))
categoria = input("Digite a categoria da viagem: econômica, executiva ou primeira classe: ").lower()
quantidade_passageiros = int(input("Digite a quantidade de passageiros: "))
desconto = 0
if categoria.lower() == "econômica":
     if quantidade_passageiros == 2:
         desconto = valor_bruto * 0.03
     elif quantidade_passageiros == 3:
         desconto = valor_bruto * 0.04
     elif quantidade_passageiros == 4:
         desconto = valor_bruto * 0.05
elif categoria.lower() == "executiva":
        if quantidade_passageiros == 2:
            desconto = valor_bruto * 0.05
        elif quantidade_passageiros == 3:
            desconto = valor_bruto * 0.07
        elif quantidade_passageiros == 4:
             desconto = valor_bruto * 0.08
elif categoria.lower() == "primeira classe":
        if quantidade_passageiros == 2:
            desconto = valor_bruto * 0.10
        elif quantidade_passageiros == 3:
            desconto = valor_bruto * 0.15
        elif quantidade_passageiros == 4:
             desconto = valor_bruto * 0.20
else:    print("Categoria inválida. Por favor, escolha entre econômica, executiva ou primeira classe.")
valor_liquido = valor_bruto - desconto
valor_medio_por_passageiro = valor_liquido / quantidade_passageiros
print(f"Valor bruto da viagem: R$ {valor_bruto:.2f}")
print(f"Valor da viagem com desconto: R$ {valor_liquido:.2f}")
print(f"Valor médio por passageiro: R$ {valor_medio_por_passageiro:.2f}")