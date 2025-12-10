salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# TODO Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов
balance = 0
max_deficit = 0

for month in range(months):
    balance -= spend  # Вычитаем траты текущего месяца
    balance += salary  # Прибавляем зарплату

    if balance < 0 and abs(balance) > max_deficit:
        max_deficit = abs(balance)

    spend *= (1 + increase)  # Увеличиваем траты для следующего месяца

# Подушка безопасности должна покрыть максимальный дефицит
safety_buffer = max_deficit

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов: {safety_buffer:.0f}")
