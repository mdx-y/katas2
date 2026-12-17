def sum_ascii(names):

    asciiscorelist = []
    asciiscore = 0
    nameslower = [name.lower() for name in names]
    

    for name in nameslower:

        asciiscore = 0

        for letter in name:

            asciiscore += ord(letter)
            

        asciiscorelist.append(asciiscore)

    highscorenamelocation = asciiscorelist.index(max(asciiscorelist))

    print(highscorenamelocation)



    return names[highscorenamelocation]






def test_for_highest_scoring_name():

    assert sum_ascii(["John" , "Amy" , "Priyanka"]) == "Priyanka"