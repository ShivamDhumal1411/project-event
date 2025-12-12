from django.contrib import admin
from django.urls import path
from blogapp.views import home, post_detail
from blogapp.views import show_employees
from blogapp.views import*


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('post/<int:post_id>/', post_detail, name='post_detail'),
    path("employees/", show_employees, name="employees"),
    path("customers/", show_customers, name="customer_list"),
    path('customers/', customer_list, name='customer_list'),
    path('add/',add_customer, name='add_customer'),
    path('edit/<int:pk>/',update_customer, name='update_customer'),
    path('delete/<int:pk>/', delete_customer, name='delete_customer'),
    path('customers1/', show_details, name='show_details'),
    path('customer2/<int:id>/', customerdetails),

]


