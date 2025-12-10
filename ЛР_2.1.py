money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов
months = 0
balance = money_capital

while balance >= 0:
    balance += salary      # Получаем зарплату
    balance -= spend      # Тратим деньги
    if balance < 0:
        break
    months += 1
    spend *= (1 + increase)  # Увеличиваем траты на 5% для следующего месяца

print("Количество месяцев, которое можно протянуть без долгов:", months)
