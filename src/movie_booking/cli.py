import argparse

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main():
    parser = argparse.ArgumentParser(description="Book tickets for a movie.")
    parser.add_argument("--title", default="The Batman", help="movie title")
    parser.add_argument("--seats", type=int, default=20, help="starting seat count")
    parser.add_argument("--customer", default="Alex", help="customer name")
    parser.add_argument("--age", type=int, default=25, help="customer age")
    parser.add_argument("--tickets", type=int, default=2, help="tickets to book")
    args = parser.parse_args()

    if args.seats < 0:
        parser.error("--seats must be zero or greater")

    movie = Movie(args.title, args.seats)
    customer = Customer(args.customer, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)

    print(f"Movie: {movie.title}")
    print(result["message"])
    if result["success"]:
        print(f"Tickets booked: {result['tickets']}")
    print(f"Available seats: {movie.available_seats}")
    return 0 if result["success"] else 1
