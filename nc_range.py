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
            





print(nc_range(5 , 2, 2))




