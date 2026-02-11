from .toy import Toy
from .book import Book
from .videoGame import Videogame

class GiftFactory:
    @staticmethod
    def create_gift(gift_type):
        if gift_type == "Toy":
            return Toy()
        if gift_type == "Book":
            return Book()
        if gift_type == "Video Game":
            return Videogame()
        raise ValueError("Unknown gift type")
    



