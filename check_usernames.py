def check_usernames(usernames):

    all_usernames_valid = True

    for username in usernames:

        if 20 >= len(username) >= 5:

            all_usernames_valid = True

        else:

            all_usernames_valid = False
            break

        if username == username.lower():

            all_usernames_valid = True

        else:
            all_usernames_valid = False
            break

        for char in username:
            if char.isalnum():
                all_usernames_valid = True
            elif char == "_":
                all_usernames_valid = True
            else:
                all_usernames_valid = False
                break

    return all_usernames_valid





















#testing area 

def test_names_are_longer_than_5():

    assert check_usernames(["matthew" , "jason"]) == True

def test_name_is_uppercase():

    assert check_usernames(["HELLO" , "WOWW"]) == False

def test_if_longer_than_20_char():

    assert check_usernames(["reallylongusernameexample"]) == False

def test_allowed_chars():

    assert check_usernames(["jacob_28" , "steven_09"]) == True

def test_not_allowed_chars():

    assert check_usernames(["jacob! , matthew"]) == False