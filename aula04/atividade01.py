#uma instituição de ensino precisa calcular a média bimestral composta por teste (nota_01) e prova (nota_02)
#crie um algoritimo que solicite as duas notas ao usuário, calcule a mmédia e imprima o resultado no final
nota_01 = float(input("Qual a nota da prova 1: "))
nota_02 = float(input("Qual a nota da prova 2? "))

calc_media = float(nota_01 + nota_02)/2

print(f"A média final é {calc_media:.2f}")