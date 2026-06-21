from django.urls import path
from django.contrib import admin
from django.views.generic.base import RedirectView
from django.contrib.auth.views import LoginView, LogoutView
from ecom import views

urlpatterns = [
    # Admin URLs
    path('admin/', admin.site.urls),
    path('view-customer/', views.is_customer, name='view-customer'),
    path('adminclick/', views.adminclick_view, name='adminclick'),
    path('admin/login/', views.admin_login_view, name='admin-login'),
    path('adminlogin/', LoginView.as_view(template_name='ecom/adminlogin.html'), name='adminlogin'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin-dashboard'),
    path('admin-products/', views.admin_products_view, name='admin-products'),
    path('update-product/<int:product_id>/', views.update_product, name='update-product'),
    path('admin-add-product/', views.admin_add_product_view, name='admin-add-product'),
    path('admin-view-booking/', views.admin_view_booking_view, name='admin-view-booking'),
    path('delete-order/<int:pk>/', views.delete_order_view, name='delete-order'),
    path('delete-product/<int:pk>/', views.delete_product, name='delete-product'),
    path('update-order/<int:pk>/', views.update_order_view, name='update-order'),

    # Customer URLs
    path('', views.home_view, name='home'),
    path('afterlogin/', views.afterlogin_view, name='afterlogin'),
    path('aboutus/', views.aboutus_view, name='aboutus'),
    path('contactus/', views.contactus_view, name='contactus'),
    path('search/', views.search_view, name='search'),
    path('send-feedback/', views.send_feedback_view, name='send-feedback'),
    path('view-feedback/', views.view_feedback_view, name='view-feedback'),
    path('customersignup/', views.customer_signup_view, name='customersignup'),
    path('customerlogin/', LoginView.as_view(template_name='ecom/customerlogin.html'), name='customerlogin'),
    path('customersignup/customerlogin/', RedirectView.as_view(url='/customerlogin/')),

    # Customer Dashboard URLs
    path('customer-home/', views.customer_home_view, name='customer-home'),
    path('my-order/', views.my_order_view, name='my-order'),
    path('my-profile/', views.my_profile_view, name='my-profile'),
    path('edit-profile/', views.edit_profile_view, name='edit-profile'),
    path('download-invoice/<int:orderID>/<int:productID>/', views.download_invoice_view, name='download-invoice'),
    path('add-to-cart/<int:pk>/', views.add_to_cart_view, name='add-to-cart'),
    path('cart/', views.cart_view, name='cart'),
    path('remove-from-cart/<int:pk>/', views.remove_from_cart_view, name='remove-from-cart'),
    path('customer-address/', views.customer_address_view, name='customer-address'),
    path('payment-success/', views.payment_success_view, name='payment-success'),
    path('logout/', views.logout_view, name='logout'),
    path('logout/', LogoutView.as_view(template_name='ecom/logout.html'), name='logout'),
]
