# Aluno: Felipe  RM:573672
# Exercício 01 - Votação de dia da semana

segunda = 0
terca = 0
quarta = 0
quinta = 0
sexta = 0

colaboradores = int(input("Informe o número de colaboradores: "))

semana = ["segunda-feira", "terca-feira", "quarta-feira", "quinta-feira", "sexta-feira"]

for i in range(colaboradores):
    voto = input("Informe o dia da sua preferência (segunda-feira, terça-feira, quarta-feira, quinta-feira, sexta-feira): ").lower()
    if voto in semana:
        if voto == "segunda-feira":
            segunda = segunda + 1
        elif voto == "terca-feira":
            terca = terca + 1
        elif voto == "quarta-feira":
            quarta = quarta + 1
        elif voto == "quinta-feira":
            quinta = quinta + 1
        elif voto == "sexta-feira":
            sexta = sexta + 1
    else:
        print("Dia inválido! Tente novamente.")

if segunda > terca and segunda > quarta and segunda > quinta and segunda > sexta:
    print("O dia escolhido pelos colaboradores é: segunda-feira")
elif terca > segunda and terca > quarta and terca > quinta and terca > sexta:
    print("O dia escolhido pelos colaboradores é: terça-feira")
elif quarta > segunda and quarta > terca and quarta > quinta and quarta > sexta:
    print("O dia escolhido pelos colaboradores é: quarta-feira")
elif quinta > segunda and quinta > terca and quinta > quarta and quinta > sexta:
    print("O dia escolhido pelos colaboradores é: quinta-feira")
elif sexta > segunda and sexta > terca and sexta > quarta and sexta > quinta:
    print("O dia escolhido pelos colaboradores é: sexta-feira")
else:
    print("Houve um empate!")