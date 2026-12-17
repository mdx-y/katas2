def order_veg(veglist):

    sortedveglist = sorted(veglist, key=lambda d: d["quantity"])
    return sortedveglist


def test_order_veg():

    assert order_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
]) == [
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
]