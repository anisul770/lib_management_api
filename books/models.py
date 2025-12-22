from django.db import models
from users.models import Author,User

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100,unique=True)
    description = models.TextField(blank=True,null=True)
    
    def __str__(self):
        return self.name
    
class Book(models.Model):
    AVAILABLE = 'Available'
    UNAVAILABLE = 'Unavailable'
    STATUS_CHOICES = [
        (AVAILABLE,'Available'),
        (UNAVAILABLE,'Unavailable')
    ]
    title = models.CharField(max_length=150)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default=AVAILABLE)
    author = models.ForeignKey(Author,on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.title} of {self.author.name}"
    

class BorrowRecord(models.Model):
    BORROWED = 'Borrowed'
    RETURNED = 'Returned'
    OVERDUE = 'Overdue'
    STATUS_CHOICES = [
        (BORROWED,'Borrowed'),
        (RETURNED,'Returned'),
        (OVERDUE, 'Overdue'),
    ]
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    member = models.ForeignKey(User,on_delete=models.DO_NOTHING)
    borrow_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default=BORROWED)