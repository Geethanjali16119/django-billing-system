from .models import Product


def calculate_bill(products):

    items = []

    total_without_tax = 0
    total_tax = 0

    for p in products:

        product = Product.objects.get(product_id=p["product_id"])

        quantity = int(p["quantity"])

        price = product.unit_price * quantity

        tax = price * (product.tax_percentage / 100)

        total = price + tax

        total_without_tax += price
        total_tax += tax

        items.append({
            "product": product.name,
            "quantity": quantity,
            "unit_price": product.unit_price,
            "tax": tax,
            "total": total
        })

    net = total_without_tax + total_tax

    return items, total_without_tax, total_tax, net


def calculate_balance(balance, shop_denoms):

    result = {}

    for value,count in shop_denoms.items():

        needed = balance // value

        give = min(needed,count)

        result[value] = give

        balance -= give * value

    return result



def calculate_balance_denominations(balance, denominations):
    result = {}

    for d in denominations:
        count = balance // d
        result[d] = count
        balance = balance % d

    return result
