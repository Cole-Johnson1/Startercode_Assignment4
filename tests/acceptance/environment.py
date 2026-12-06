from drivers.booking_driver import BookingDriver


def before_scenario(context, scenario):
    context.driver = BookingDriver()
