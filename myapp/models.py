from django.db import models
# Create your models here.
    
class employee(models.Model):
    name=models.CharField(max_length=100)
    employee_ID=models.CharField(max_length=100)
    salary=models.IntegerField()
    status=models.CharField(max_length=100)
    department=models.CharField(max_length=100)
    
    
    def  _str_(self):
        return self.name
    
    
    