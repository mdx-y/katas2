from get_frequencies import get_frequencies

def get_most_repeated(text):

    textdict = get_frequencies(text)

    most_repeated = max(textdict.values())

    equaltomost = [key for key, frequency in textdict.items() if frequency == most_repeated]

    equaltomost = sorted(equaltomost)
    print(equaltomost)

    return equaltomost[0]


def test_get_repeated_one_is_most():

    assert get_most_repeated("Hello World") == "l"

def test_get_repeated_multiple_are_most():

    assert get_most_repeated("ll hh aa") == "a"