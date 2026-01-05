from django.urls import path
from Admin_app import views

urlpatterns=[
    path ('Dashboard_page/', views.Dashboard_page, name="Dashboard_page"),
    path ('Add_category/', views.Add_category, name="Add_category"),
    path ('save_category/', views.save_category, name="save_category"),
    path ('Display_category/', views.Display_category, name="Display_category"),
    path('edit_category/<int:data_id>/', views.edit_category, name="edit_category"),
    path('delete_category/<int:data_id>/', views.delete_category, name="delete_category"),
    path('update_category/<int:data_id>/', views.update_category, name="update_category"),
    path ('Add_product/', views.Add_product, name="Add_product"),
    path('display_product/', views.display_product, name="display_product"),
    path ('save_product/', views.save_product, name="save_product"),
    path ('edit_product/<int:data_id>/', views.edit_product, name="edit_product"),
    path ('delete_product/<int:data_id>/', views.delete_product, name="delete_product"),
    path ('update_product/<int:data_id>/', views.update_product, name="update_product"),
    path ('Admin_login_page/', views.Admin_login_page, name="Admin_login_page"),
    path ('Admin_login/', views.Admin_login, name="Admin_login"),
    path ('Admin_logout/', views.Admin_logout, name="Admin_logout"),

]