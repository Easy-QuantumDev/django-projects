

from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(max_length=555,blank=True)

    def __str__(self):
        return self.name


class Ticket(models.Model):

    PRIORITY_OPTIONS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    STATUS_OPTIONS = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    title = models.CharField(max_length=255)

    description = models.TextField(max_length=555)
    
    category =models.ForeignKey(Category,models.PROTECT)

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_OPTIONS
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_OPTIONS
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    assigned_to = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='assigned_tickets')


    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    def __str__(self):
        return self.title

class Reply(models.Model):
    
    ticket = models.ForeignKey(Ticket,on_delete=models.CASCADE,related_name='replies')    

    user = models.ForeignKey(User,models.CASCADE,related_name='replies')

    
    message = models.TextField(max_length=600)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ticket.title
    
    
    

    