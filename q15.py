from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass


class UPI(Payment):

    def pay(self):
        print("Payment made using UPI")


class CardPayment(Payment):

    def pay(self):
        print("Payment made using Card")


upi = UPI()
card = CardPayment()

upi.pay()
card.pay()