# Calculadora de Porcentagem em Python

Este projeto é um script simples em Python para calcular a porcentagem de um valor.

## Descrição

O usuário digita um valor total e uma porcentagem, e o programa calcula quanto corresponde essa porcentagem do valor total, exibindo o resultado formatado com duas casas decimais.

## Código

```python
valor_total = float(input("digite o valor total: "))
porcentagem = float(input("digite a porcentagem: "))

valor_porcentagem = valor_total * (porcentagem / 100)

print(f"O valor de {porcentagem}% de {valor_total} é: {valor_porcentagem:.2f}")
