# Movie Ticket Booking System

CSCN73010 Assignment 4. Requires Python 3.10 or newer.

## Build and run the package

Run from the repository root in PowerShell.

```powershell
python -m venv .venv-build
.\.venv-build\Scripts\python.exe -m pip install build
.\.venv-build\Scripts\python.exe -m build
Get-ChildItem .\dist

python -m venv .venv-wheel
.\.venv-wheel\Scripts\python.exe -m pip install --no-deps .\dist\movie_booking_system-1.0.0-py3-none-any.whl
.\.venv-wheel\Scripts\movie-booking.exe --title "The Batman" --seats 20 --age 25 --tickets 2
```

You can also run the installed application with `python -m movie_booking`. The program prints the booking result and remaining seats. Its exit code is 0 for an accepted booking and 1 for a rejected booking.

## Run the automated tests

```powershell
python -m venv .venv-test
.\.venv-test\Scripts\python.exe -m pip install ".[test]"
.\.venv-test\Scripts\python.exe -m pytest -q tests/unit
.\.venv-test\Scripts\python.exe -m behave tests/acceptance
```

The feature file under `tests/acceptance` describes booking behaviour. The step definitions call the Application Driver in `drivers/booking_driver.py`. The driver creates the domain objects, calls the booking system, and exposes the booking outcome and seat count. A fresh driver is created for every scenario.
