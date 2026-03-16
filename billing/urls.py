from django.urls import path
from . import views

urlpatterns = [

    # Billing page
    path('', views.billing_page, name='billing_page'),

    # Generate bill
    # path('generate-bill/', views.generate_bill, name='generate_bill'),

    # Purchase history
    path('purchase-history/', views.purchase_history, name='purchase_history'),

    # Purchase details
    path('purchase/<int:purchase_id>/', views.purchase_detail, name='purchase_detail'),

]