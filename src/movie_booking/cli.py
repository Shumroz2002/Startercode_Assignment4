from movie_booking import __version__
from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    print(f"Movie Ticket Booking System v{__version__}")
    print("-" * 40)

    system = BookingSystem()
    movie = Movie("The Batman", 20)
    print(f"Movie: {movie.title} | Seats available: {movie.available_seats}")

    john = Customer("John", 25)
    result = system.book_ticket(john, movie, 2)
    print(f"{john.name} (age {john.age}) books 2 tickets -> {result['message']}")
    print(f"Seats left: {movie.available_seats}")

    tim = Customer("Tim", 10)
    result = system.book_ticket(tim, movie, 1)
    print(f"{tim.name} (age {tim.age}) books 1 ticket -> {result['message']}")
    print(f"Seats left: {movie.available_seats}")


if __name__ == "__main__":
    main()