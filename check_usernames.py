def check_usernames(usernames):

    all_usernames_valid = True

    for username in usernames:

        if len(username) >= 5:

            all_usernames_valid = True

        else:

            all_usernames_valid = False
            break

    return all_usernames_valid





















#testing area 

def test_names_are_longer_than_5():

    assert check_usernames(["Matthew" , "Jason"]) == True

def test_if_name_shorter_than_5():

    assert check_usernames(["Matt" , "Jason"]) == False