from django import forms
from .models import Ticket,Reply

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = [
            'title',
            'description',
            'category',
            'priority',
        ]

class ReplyForm(forms.ModelForm):

    class Meta:
        model = Reply
        fields = ['message']

        widgets = {
            'message': forms.Textarea(
                attrs={
                    'placeholder': 'Write your reply...',
                    'rows': 5,
                }
            )
        }             