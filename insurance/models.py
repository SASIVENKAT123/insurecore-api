from django.db import models
from django.contrib.auth.models import User
 
# Create your models here.
class InsurancePlan(models.Model):
    name = models.CharField(max_length = 100)
    description = models.TextField()
    premium = models.DecimalField(max_digits = 15, decimal_places=2)
    coverage_amount = models.DecimalField(max_digits = 15, decimal_places=2)
    duration_months = models.PositiveIntegerField()
    is_active =models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Policy(models.Model):

    STATUS_CHOICES = [
        ('PENDING','Pending'),
        ('ACTIVE','Active'),
        ('EXPIRED','Expired'),
        ('CANCELLED','Cancelled')
    ]
    policy_number = models.CharField(max_length = 30,unique = True)
    user = models.ForeignKey(User , on_delete= models.CASCADE)
    plan = models.ForeignKey(InsurancePlan,on_delete = models.PROTECT)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length =10,choices=STATUS_CHOICES,default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.policy_number} - {self.user.username}'