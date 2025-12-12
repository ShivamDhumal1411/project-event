from django.db import models

# Create your models here.


class EmpDetails(models.Model):
    emp_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date = models.DateField()

    def __str__(self):
        return self.name
    
    
class CustomerDetails(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    mobile_number = models.CharField(max_length=15)
    bill_amount = models.DecimalField(max_digits=10, decimal_places=2)
    email_id = models.EmailField()

    def __str__(self):
        return self.name
