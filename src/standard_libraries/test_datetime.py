"""Dates and Times.

@see: https://docs.python.org/3/tutorial/stdlib.html#dates-and-times

The datetime module supplies classes for manipulating dates and times in both simple and complex
ways. While date and time arithmetic is supported, the focus of the implementation is on efficient
member extraction for output formatting and manipulation. The module also supports objects that
are timezone aware.
"""

import calendar
from datetime import date, timedelta
import random

DAYS_IN_MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def _day_number(year, month, day):
    """Count Gregorian days since 0001-01-01 using simple leap-year arithmetic."""
    prev_years = year - 1
    leap_years = prev_years // 4 - prev_years // 100 + prev_years // 400
    days_before_year = prev_years * 365 + leap_years
    days_before_month = sum(DAYS_IN_MONTH[:month - 1])
    if month > 2 and calendar.isleap(year):
        days_before_month += 1
    return days_before_year + days_before_month + day


def _random_valid_date(rng):
    """Pick a valid (year, month, day) tuple using the given Random instance."""
    year = rng.randint(1, 9999)
    month = rng.randint(1, 12)
    _, max_day = calendar.monthrange(year, month)
    return year, month, rng.randint(1, max_day)


def test_datetime():
    """Dates and Times"""

    real_now = date.today()
    assert real_now

    fake_now = date(2018, 8, 29)

    assert fake_now.day == 29
    assert fake_now.month == 8
    assert fake_now.year == 2018
    assert fake_now.ctime() == 'Wed Aug 29 00:00:00 2018'
    assert fake_now.strftime(
        '%m-%d-%y. %d %b %Y is a %A on the %d day of %B.'
    ) == '08-29-18. 29 Aug 2018 is a Wednesday on the 29 day of August.'

    # Dates support calendar arithmetic.
    birthday = date(1964, 7, 31)
    age = fake_now - birthday

    assert age.days == 19752


def test_date_arithmetic_properties():
    """Check date subtraction, leap boundaries, and repeated formatting with a fixed seed.

    `date.today()` is the only external clock call in `test_datetime`; `date(y, m, d)` itself
    is pure and immutable.
    """
    birthday = date(1964, 7, 31)
    anchor = date(2018, 8, 29)
    assert (anchor - birthday).days == 19752
    assert _day_number(2018, 8, 29) - _day_number(1964, 7, 31) == 19752

    # Next day after the anchor should add one day and update weekday/formatting.
    next_day = date(2018, 8, 30)
    assert (next_day.year, next_day.month, next_day.day) == (2018, 8, 30)
    assert next_day.ctime() == 'Thu Aug 30 00:00:00 2018'
    assert (next_day - birthday).days == 19753
    assert _day_number(2018, 8, 30) - _day_number(1964, 7, 31) == 19753

    # Smallest readable case and a leap-year boundary where 365-day math breaks down.
    assert (date(1, 1, 2) - date(1, 1, 1)).days == 1
    assert _day_number(1, 1, 2) - _day_number(1, 1, 1) == 1
    assert (date(2020, 3, 1) - date(2020, 2, 29)).days == 1
    assert _day_number(2020, 3, 1) - _day_number(2020, 2, 29) == 1

    rng = random.Random(30034)
    fmt = '%m-%d-%y. %d %b %Y is a %A on the %d day of %B.'
    for _ in range(120):
        ymd_a = _random_valid_date(rng)
        ymd_b = _random_valid_date(rng)
        first_a = date(*ymd_a)
        second_a = date(*ymd_a)
        date_b = date(*ymd_b)

        expected_days = _day_number(*ymd_b) - _day_number(*ymd_a)
        actual_days = (date_b - first_a).days
        assert actual_days == expected_days
        assert (first_a - date_b).days == -expected_days
        assert first_a + timedelta(days=actual_days) == date_b

        assert first_a.ctime() == second_a.ctime()
        assert first_a.strftime(fmt) == second_a.strftime(fmt)
