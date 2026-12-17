#Створіть словник у якому ключами є назви жанрів
#комп’ютерних ігор, а значеннями - назва конкретної
#гри даного жанру. Виведіть вміст словника як у вихідних даних.

games = {
    "simulations": "Euro Track Simulator",
    "adventure": "Myst",
    "rts": "Kingdom Two Crowns",
    "action": "Grand Theft Auto",
    "sports": "FIFA"
}
for i in games:
    print(i + ": " + games[i])
games["RPG"]="The Witcher 3"
for i in games:
    print(i + ": " + games[i])
