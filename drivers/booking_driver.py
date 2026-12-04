"""Application Driver Layer.

Sits between the acceptance tests and the application code.
Tests speak in business language ("book tickets", "seats remaining");
the driver translates that into calls on Movie, Customer and BookingSystem.
If the application's internals change, only this file needs updating.
"""
from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # ---- Given: set up the situation ----
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    # ---- When: perform the action ----
    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    # ---- Then: check the outcome ----
    def booking_was_successful(self):
        return self.result["success"]

    def booking_message(self):
        return self.result["message"]

    def seats_remaining(self):
        return self.movie.available_seats