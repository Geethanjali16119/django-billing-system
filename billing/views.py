from django.shortcuts import render, get_object_or_404
from .services import calculate_bill, calculate_balance
from .models import Product, Customer, Purchase, PurchaseItem, Denomination
from .tasks import send_invoice


def purchase_history(request):

    email = request.GET.get("email")

    purchases = Purchase.objects.filter(customer__email=email)

    return render(request, "billing/purchase_history.html", {

        "purchases": purchases

    })



def billing_page(request):

    if request.method == "POST":

        email = request.POST.get("email")

        product_ids = request.POST.getlist("product_id[]")
        quantities = request.POST.getlist("quantity[]")

        products = []

        for pid, qty in zip(product_ids, quantities):

            products.append({
                "product_id": pid,
                "quantity": qty
            })

        items, subtotal, tax, net = calculate_bill(products)

        paid_amount = float(request.POST.get("paid_amount"))

        balance = paid_amount - net

        # denominations = [500,50,20,10,5,2,1]
        shop_denoms = {

                500: int(request.POST.get("denom_500",0)),
                50: int(request.POST.get("denom_50",0)),
                20: int(request.POST.get("denom_20",0)),
                10: int(request.POST.get("denom_10",0)),
                5: int(request.POST.get("denom_5",0)),
                2: int(request.POST.get("denom_2",0)),
                1: int(request.POST.get("denom_1",0)),

                }

        balance_denoms = calculate_balance(balance, shop_denoms)

        customer, created = Customer.objects.get_or_create(email=email)

        purchase = Purchase.objects.create(
                customer=customer,
                total_without_tax=subtotal,
                total_tax=tax,
                net_price=net,
                amount_paid=paid_amount,
                balance_return=balance
            )


        for item in items:

            product = Product.objects.get(name=item["product"])

            PurchaseItem.objects.create(

                purchase=purchase,
                product=product,
                quantity=item["quantity"],

                unit_price=item["unit_price"],
                tax_percentage=product.tax_percentage,
                tax_amount=item["tax"],
                total_price=item["total"]

            )
        invoice_message = f"""
        Thank you for your purchase.

        Total Amount: {net}
        Paid Amount: {paid_amount}
        Balance Returned: {balance}
        """

        send_invoice.delay(email, invoice_message)

        context = {
            "items": items,
            "subtotal": subtotal,
            "tax": tax,
            "net": net,
            "balance": balance,
            "denoms": balance_denoms
        }

        return render(request, "billing/bill_result.html", context)

    return render(request, "billing/billing_form.html")


def purchase_detail(request, purchase_id):

    purchase = get_object_or_404(Purchase, id=purchase_id)

    items = PurchaseItem.objects.filter(purchase=purchase)

    context = {
        "purchase": purchase,
        "items": items
    }

    return render(request, "billing/purchase_detail.html", context)