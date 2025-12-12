from django.contrib import admin

# Register your models here.
from .models import EmpDetails
from .models import CustomerDetails


@admin.register(EmpDetails)
class EmpDetailsAdmin(admin.ModelAdmin):
    list_display = ("emp_id", "name", "department", "salary", "joining_date")



admin.site.register(CustomerDetails)