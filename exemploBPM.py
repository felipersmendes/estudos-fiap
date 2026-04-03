Nome = input("Digite seu nome: ")
print("Ola",Nome)
Idade = int(input("Digite sua idade: "))
if Idade > 100:
    print("Idade invalida")            
elif Idade <= 2:
    BPM = int(input("Por favor afira seu BPM e digite aqui: "))
    if BPM >= 120 and BPM <=140:
     print("Seu BPM esta normal")
else: print("seu BPM está fora do normal")
if Idade >= 8 and Idade <= 17:
    if BPM >= 80 and BPM <= 100:
        print("Seu BPM esta normal")
    else: print("seu BPM está fora do normal")
elif Idade >= 18 and Idade <= 60:
    if BPM >= 70 and BPM <= 80:
        print("seu BPM está Norma")
    else: print("seu BPMestá anormal")
elif Idade >= 60 and Idade <= 100:
    if BPM >= 50 and BPM <= 60:
        print("seu BPM está normal")
    else: print("seu BPM está anormal")
