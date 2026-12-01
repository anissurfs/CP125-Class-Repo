
def get_rate_per_kg(destination):
    if destination == "Domestic":
        return 5.0
    elif destination == "International":
        return 15
    """
    Returns 5.0 for Domestic, 15.0 for International.
    """
    # TODO: Implement this function
    pass

def get_express_charge(is_express):
    if is_express == True:
       return 10.0
    else:
       return 0


def calculate_shipping_quote(weight, destination, is_express):
    final_quote = weight * get_rate_per_kg(destination) + get_express_charge(is_express)
    """
    Calculates final quote: (weight * rate) + express_charge
    """
    return final_quote
