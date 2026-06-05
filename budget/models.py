from django.db import models
from accounts.models import User
from expense.models import Categories


class Budget(models.Model):
    BUDGET_TYPE = (
        ("daily","Daily"),
        ("weekly","Weekly"),
        ("monthly","Monthly"),
        ("yearly","Yearly")
    )
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="budgets")
    category = models.ForeignKey(Categories,on_delete=models.CASCADE,related_name="budgets",null=True,blank=True)
    budget_type = models.CharField(max_length=10,choices=BUDGET_TYPE,default="monthly")
    amount = models.DecimalField(max_digits=12,decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return str(self.amount)
    

