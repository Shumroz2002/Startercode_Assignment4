Feature: Movie Ticket Booking
  As a cinema customer
  I want to book movie tickets
  So that I can reserve seats for a show

  # ---------- Successful scenarios ----------

  Scenario: Adult customer books tickets successfully
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Customer books the last remaining seats
    Given a movie has 5 available seats
    And a customer is 13 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available

  # ---------- Failure scenarios ----------

  Scenario: Underage customer cannot book tickets
    Given a movie has 20 available seats
    And a customer is 10 years old
    When the customer books 1 tickets
    Then the booking is rejected with message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario: Booking zero tickets is rejected
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 0 tickets
    Then the booking is rejected with message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Booking more tickets than available seats is rejected
    Given a movie has 3 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is rejected with message "Not enough seats available"
    And 3 seats remain available

  Scenario: Sold-out movie cannot accept bookings
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is rejected with message "Movie sold out"
    And 0 seats remain available