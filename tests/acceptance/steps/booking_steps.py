from behave import given, register_type, then, when
from parse import with_pattern


@with_pattern(r"-?\d+")
def signed_integer(value):
    return int(value)


register_type(SignedInt=signed_integer)


@given("a movie has {seats:SignedInt} available seats")
def given_movie(context, seats):
    context.driver.create_movie("The Batman", seats)


@given("a customer is {age:SignedInt} years old")
def given_customer(context, age):
    context.driver.create_customer("Alex", age)


@given("the customer has already booked the last {quantity:SignedInt} seats")
def given_last_seats_booked(context, quantity):
    context.driver.book_tickets(quantity)
    assert context.driver.booking_succeeded, context.driver.booking_message
    assert context.driver.available_seats == 0


@when("the customer books {quantity:SignedInt} tickets")
def when_customer_books(context, quantity):
    context.driver.book_tickets(quantity)


@then("the booking is accepted")
def then_booking_succeeds(context):
    assert context.driver.booking_succeeded, context.driver.booking_message


@then('the booking is rejected with "{message}"')
def then_booking_is_rejected(context, message):
    assert not context.driver.booking_succeeded, "The booking was accepted"
    assert context.driver.booking_message == message, context.driver.booking_message


@then("{seats:SignedInt} seats remain available")
def then_seats_remain(context, seats):
    assert context.driver.available_seats == seats, (
        f"Expected {seats} seats, found {context.driver.available_seats}"
    )
