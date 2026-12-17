def get_frequencies(text):

    frequenciedict = {}

    for letter in text:

        if letter.isalpha():

           if letter not in frequenciedict:
              frequenciedict[letter] = 1
           else:
              frequenciedict[letter] += 1

    return frequenciedict



def test_get_frequencies():

   assert get_frequencies("hello world") == {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
   