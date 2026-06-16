from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin','Admin'),
        ('employee','Employee'),
        ('repair','Repair')
    )

    role = models.CharField(max_length=20,choices=ROLE_CHOICES)
    number = models.PositiveIntegerField(null=True,blank=True)
    salary = models.PositiveIntegerField(null=True,blank=True)

class AssetType(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Asset(models.Model):

    STATUS_CHOICES = (
        ('pending','Pending'),
        ('approved','Approved')
    )

    name = models.CharField(max_length=50)
    type = models.ForeignKey(AssetType,on_delete=models.CASCADE)
    serial_number = models.CharField(max_length=50,unique=True)
    purchase_date = models.DateField()
    status = models.CharField(max_length=50,choices=STATUS_CHOICES,default='pending')

    def __str__(self):
        return self.name
    
class InventoryItem(models.Model):
    item_type = models.ForeignKey(AssetType,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    threshold = models.PositiveIntegerField(default=1)

    def is_low_stock(self):
        return self.quantity < self.threshold
    
    def __str__(self):
        return f"{self.item_type.name} - {self.quantity}"
    

class Assignment(models.Model):
    asset = models.ForeignKey(Asset,on_delete=models.CASCADE)
    employee = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    date_assigned = models.DateField(auto_now_add=True)
    date_returned = models.DateField(null=True,blank=True)

    def save(self,*args, **kwargs):
        if not self.pk:
            inventory = InventoryItem.objects.get(
                item_type = self.asset.type
            )

            inventory.quantity -= 1
            inventory.save()
        super().save(*args,**kwargs)
 
class RepairTicket(models.Model):

    REPAIR_TICKET_CHOICE = (
        ('open','Open'),
        ('in_progress','In Progress'),
        ('completed','Completed'),
        ('rejected','Rejected')
    )
    employee = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    asset = models.ForeignKey(Asset,on_delete=models.CASCADE)
    issue = models.TextField()
    status = models.CharField(max_length=50,choices=REPAIR_TICKET_CHOICE,default='open')
    assigned_technician = models.ForeignKey(CustomUser,on_delete=models.CASCADE,
                                            null=True,blank=True,related_name='technician')

    def __str__(self):
        return f"{self.asset.name} - {self.status}"