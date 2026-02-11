from facade.santaClauss import SantaClauss
from command.giftOrderCommand import GiftOrderCommand
from strategy.reindeerDelivery import ReindeerDelivery
def main():
    santaclauss = SantaClauss()
    gift_order = GiftOrderCommand(santaclauss)

    gift_order.execute('Toy', ReindeerDelivery())

if __name__ == "__main__":
    main()
