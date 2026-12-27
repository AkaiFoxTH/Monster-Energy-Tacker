'''
OKKKK esse é apenas um teste
eu irei ver quantos monster eu tomo em um mês
'''

print("===== Monter Energy Tracker =====")

print("Olá, seja bem-vindo ao Monster Energy Tracker! Aqui você poderá registrar a quantidade de Monster Energy que você " \
"consome em um mês.")

print("\n==== CADASTRO DO USUÁRIO ====")
nome = input("Digite seu nome: ")
while True:
    mes = int(input("Digite o mês que deseja registrar (ATENÇÃO digite o número do mês): "))
    if 1 <= mes <= 12:
        break
    else:
        print("Mês inválido. Digite novamente.")

while True:
    dias = int(input("Digite a quantidade de dias que tem no mês: "))
    if dias >= 28 and dias <= 31:
        break
    else:
        print("Quantidade inválida. Digite novamente.")


print(f"\n==== REGISTRO DE CONSUMO - {mes} ====")
quantidade_total = 0

for dia in range(1, dias + 1):
    while True:
        quantidade = int(input(f"Digite a quantidade de Monster Energy consumida no dia {dia}: "))
        if quantidade >= 0:
            break
        else:
            print("Quantidade inválida. Digite novamente.")

    quantidade_total += quantidade
    input(f"Pressione Enter para registrar o consumo do próximo dia...")
    print("\033[H\033[J", end="")

print(f"\n==== RELATÓRIO DE CONSUMO - {mes} ====")
print(f"Total de Monster Energy consumida no mês {mes}: {quantidade_total} latas, equivalente a {quantidade_total * 473} ml.")