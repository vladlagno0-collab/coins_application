from data.coins import coins
from srs.coins_operations import show_coins,add_coins


def main():
    flag = True
    while flag:
        print("""
        1- показати перелік монет в базі
        2- додати монету
        3- видалити монету""")
        user=input('Введи свій вибір:').strip()

        match user:
            case '1':
                show_coins()
            case '2':
                add_coins()
            case '3':
                pass

if __name__ == '__main__':
    main()



