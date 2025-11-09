from django.db import models
class Employee(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    city=models.CharField(max_length=100)
    address=models.CharField(max_length=200)
    department=models.CharField(max_length=50)
    dob=models.DateField(null=True,blank=True)
    date_joined=models.DateField(null=True,blank=True)
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


