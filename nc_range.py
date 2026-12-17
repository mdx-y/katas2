def nc_range(lengthvalue, startvalue=None, stepvalue=None):

    output = []
    skipcount = 0

    if startvalue == None and stepvalue == None:
        for x in range(0, lengthvalue):
            output.append(x)

    elif stepvalue == None:
        for x in range(startvalue , startvalue + lengthvalue):
            output.append(x)

    else:
        for x in range(0, lengthvalue):
            output.append(startvalue+skipcount)
            skipcount += stepvalue

        

    return output
            





def test_nc_range_one_variable():

    assert nc_range(5) == [0,1,2,3,4]

def test_nc_range_two_variable():

    assert nc_range(5 , 2) == [2,3,4,5,6]

def test_nc_range_three_variables():

    assert nc_range(5 ,2 , 2) == [2,4,6,8,10]




