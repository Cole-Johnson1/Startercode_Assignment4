from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    """Expose booking actions and observable results to the acceptance tests."""

    def __init__(self):
        self.system = BookingSystem()

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    @property
    def booking_succeeded(self):
        return self.result["success"]

    @property
    def booking_message(self):
        return self.result["message"]

    @property
    def available_seats(self):
        return self.movie.available_seats
