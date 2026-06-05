from django.db import models
from accounts.models import User 


class IncomeCategory(models.Model):
    CATEGORY_CHOICES = (
        ("salary", "Salary"),
        ("freelance", "Freelance"),
        ("investment", "Investment"),
        ("business", "Business"),
        ("gift", "Gift"),
        ("other", "Other"),
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name 
    

class IncomeSource(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,)
    name=models.CharField(max_length=100)
    description=models.TextField(blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name
    
    
class Income(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    category=models.ForeignKey(IncomeCategory,on_delete=models.PROTECT)
    source=models.ForeignKey(IncomeSource,on_delete=models.PROTECT)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.TextField(max_length=225)
    income_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.get_name_display()
    

class RecurringIncome(models.Model):
    FREQUENCY_CHOICES=(
        ("daily","Daily"),
        ("weekly","Weekly"),
        ("monthly","Monthly"),
        ("yearly","Yearly")
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    categories=models.ForeignKey(IncomeCategory,on_delete=models.PROTECT)
    source=models.ForeignKey(IncomeSource,on_delete=models.PROTECT)
    amount=models.DecimalField(max_digits=10,decimal_places=3)
    frequency=models.CharField(max_length=20,choices=FREQUENCY_CHOICES)
    description=models.CharField(max_length=200) 
    start_date=models.DateField()
    next_due_date = models.DateField()
    is_active=models.BooleanField(default=True)
    def __str__(self):
        return str(self.amount)
    





    
