def remove_duplicates(duplicateslist):

    return list(dict.fromkeys(duplicateslist))

def remove_duplicates2(duplicateslist):
    newlist = []
    for i in duplicateslist:
        if i not in newlist:
            newlist.append(i)
            
    return newlist




def test_remove_dupes():

    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]

def test_remove_dupes2():

    assert remove_duplicates2([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]