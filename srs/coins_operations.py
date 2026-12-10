from data.coins import coins
import tabulate as tab

def show_coins():

    print(tab.tabulate(coins))

    # Варіант 1

    # for i in coins:
    #      print(f'ім\'я - {i["name"]}\n'
    #           f'рік- {i["year"]}\n'
    #           f'країна- {i["country"]}\n ')


def add_coins(**kwargs):
    pass