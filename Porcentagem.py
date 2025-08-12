valor_total = float(input("digite o valor total: "))
porcentagem = float(input("digite a porcentagem: "))

valor_porcentagem = valor_total * (porcentagem / 100)

print(f"O valor de {porcentagem}% de {valor_total} é: {valor_porcentagem:.2f}")