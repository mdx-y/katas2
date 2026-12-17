def get_distinct_letters(text1 , text2):

    uniquecharacters = ""

    for character in text1:
        if character not in text2:
            uniquecharacters += character
    for character in text2:
        if character not in text1:
            uniquecharacters += character


    uniquecharacters = uniquecharacters.lower()
    sorteduniquecharacters = "".join(sorted(uniquecharacters))
    return sorteduniquecharacters


print(get_distinct_letters("Hello" , "World"))