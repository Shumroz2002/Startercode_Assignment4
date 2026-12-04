"""Step definitions: connect each Given/When/Then line to the Application Driver.

These functions never touch Movie, Customer or BookingSystem directly.
They only talk to BookingDriver.
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from drivers.booking_driver import BookingDriver

# Load every scenario in the feature file
scenarios("booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


# ---------- Given ----------

@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie("The Batman", seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.create_customer("Test Customer", age)


# ---------- When ----------

@when(parsers.parse("the customer books {count:d} tickets"))
def customer_books(driver, count):
    driver.book_tickets(count)


# ---------- Then ----------

@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_was_successful()


@then(parsers.parse('the booking is rejected with message "{message}"'))
def booking_rejected(driver, message):
    assert not driver.booking_was_successful()
    assert driver.booking_message() == message


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remain(driver, seats):
    assert driver.seats_remaining() == seats