"""Utility functions for sorting and numerical calculations."""


def bubble_sort(items):
    """Return a sorted copy of the provided items.

    Parameters
    ----------
    items : iterable
        Items that can be compared and sorted.

    Returns
    -------
    list
        A new list containing the items in ascending order.
    """
    # This bubble_sort function has been refactored.
    items = items.copy()

    for i in range(len(items)):
        swapped = False
        for j in range(len(items) - i - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break

    return items


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Parameters
    ----------
    numbers : iterable
        A collection of numeric values.

    Returns
    -------
    number
        The sum of each number squared.
    """
    # This sum_of_squares function has been simplified.
    return sum(n**2 for n in numbers)