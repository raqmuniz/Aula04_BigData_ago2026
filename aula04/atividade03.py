salario = float(input('Salário: '))
vendas = float(input('Vendas: '))

if vendas >=5000:
    salario += 500 #é o mesmo que salario = salario + 500
    print(f'Salário: {salario}')
    
elif vendas >= 3000:
    salario += 250
    print(f'Salario: {salario} valor ')

else:
    print(f'Você não terá bonus. Vendas {salario}')