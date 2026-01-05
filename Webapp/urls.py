from django.urls import path
from Webapp import views

urlpatterns=[
    path('Home_page/', views.Home_page, name="Home_page"),
    path('About_page/', views.About_page, name="About_page"),
    path('All_products/', views.All_products, name="All_products"),
    path('Contact_page/', views.Contact_page, name="Contact_page"),
    path('Filtered_products/<cat_name>/', views.Filtered_products, name="Filtered_products"),
    path('Single_product/<int:pro_id>/', views.Single_product, name="Single_product"),
    path('Signin_signup/', views.Signin_signup, name="Signin_signup"),
    path('save_signin_sinup/', views.save_signin_sinup, name="save_signin_sinup"),
    path('save_contact/', views.save_contact, name="save_contact"),
    path('User_login/', views.User_login, name="User_login"),
    path('User_logout/', views.User_logout, name="User_logout"),
    path('Help_page/', views.Help_page, name="Help_page"),
    path('Support_page/', views.Support_page, name="Support_page"),
    path('Cart_page/', views.Cart_page, name="Cart_page"),
    path('Checkout_page/', views.Checkout_page, name="Checkout_page"),

    ]