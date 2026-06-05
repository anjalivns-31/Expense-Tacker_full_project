from django.db import models
from accounts.models import User 


class Categories(models.Model):
    user=models.ForeignKey(User,on_delete=models.PROTECT,null=True,blank=True)
    name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    is_custom=models.BooleanField(default=False)
    def __str__(self):
        return self.name


class Expense(models.Model):
    PAYMENT_METHODS=(
        ("cash","Cash"),
        ("credit_card","Credit Card"),
        ("debit_card","Debit Card"),
        ("digital_wallet","Digital Wallet"),
        ("bank_transfer","Bank Transfer"),   
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    categories=models.ForeignKey(Categories,on_delete=models.PROTECT)
    amount=models.DecimalField(max_digits=10,decimal_places=3)
    description=models.CharField(max_length=500)
    notes=models.TextField(blank=True,null=True)
    payment_mode=models.CharField(max_length=20,choices=PAYMENT_METHODS)
    expense_date=models.DateField()
    is_deleted=models.BooleanField(default=False)
    def __str__(self):
        return self.description
    

class RecurringExpense(models.Model):
    FREQUENCY_CHOICES=(
        ("daily","Daily"),
        ("weekly","Weekly"),
        ("monthly","Monthly"),
        ("yearly","Yearly")
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    categories=models.ForeignKey(Categories,on_delete=models.PROTECT)
    amount=models.DecimalField(max_digits=10,decimal_places=3)
    payment_mode=models.CharField( max_length=20,choices=Expense.PAYMENT_METHODS)
    frequency=models.CharField(max_length=20,choices=FREQUENCY_CHOICES)
    description=models.CharField(max_length=200) 
    next_due_date = models.DateField()
    is_active=models.BooleanField(default=True)
    def __str__(self):
        return self.description 
    

    






