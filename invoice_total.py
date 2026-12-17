def invoice_total(itemprices , discount=0):

    if discount == 0:
        return sum(itemprices)

    else:

        totalprice = sum(itemprices)

        discountmultiplier = 1 - (discount/100)

        discountprice = round(totalprice * discountmultiplier , 2)

        return discountprice



def test_for_discount():

    assert invoice_total([10 , 25.50 , 4.49] , 10) == 35.99

        


