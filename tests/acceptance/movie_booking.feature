Feature: Movie ticket booking
  Customers who meet the age requirement can book available seats.

  Scenario: Adult customer books two tickets
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is accepted
    And 18 seats remain available

  Scenario: Customer at the minimum age fills the remaining seats
    Given a movie has 3 available seats
    And a customer is 13 years old
    When the customer books 3 tickets
    Then the booking is accepted
    And 0 seats remain available

  Scenario: Customer below the minimum age is rejected
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 tickets
    Then the booking is rejected with "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario Outline: Customer requests a nonpositive quantity
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected with "Invalid ticket quantity"
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -1       |

  Scenario: Customer requests more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 4 tickets
    Then the booking is rejected with "Not enough seats available"
    And 3 seats remain available

  Scenario: Customer tries to book again after taking the last seats
    Given a movie has 2 available seats
    And a customer is 25 years old
    And the customer has already booked the last 2 seats
    When the customer books 1 tickets
    Then the booking is rejected with "Movie sold out"
    And 0 seats remain available
