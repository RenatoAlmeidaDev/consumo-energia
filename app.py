
# Entrada de Dados
aparelho = input("Qual é o aparelho? ")
potencia = int(input("Digite a pontência do aparelho, em watts: "))
horasDias = int(input("Qual o tempo médio de uso diário, em horas: "))
valorTarifaEnergia = 0.80

# Processamento dos dados - potência do aparelho multiplicado pelo tempo de uso
consumoMensal = int(potencia * horasDias * 30) / 1000

# Saída dos dados usando f-string
print("Aparelho: ", aparelho)
print("Potência: ", potencia, "W")
print("Uso diário: ", horasDias, "h")
print(f"Tarifa: R$ {valorTarifaEnergia:.2f}")
print('Consumo médio mensal: ', consumoMensal, 'KWh/mês')
print(f"Valor estimado a ser pago: R$ {consumoMensal * valorTarifaEnergia:.2f}")