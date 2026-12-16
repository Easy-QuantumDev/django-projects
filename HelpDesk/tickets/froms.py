from django import forms
from .models import Ticket,Reply
from django.contrib.auth.models import User, Group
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

class TicketStatusForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['status']          





class TicketAssignmentForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['assigned_to']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        support_group = Group.objects.get(name='Support')

        self.fields['assigned_to'].queryset = User.objects.filter(
            groups=support_group,
            is_active=True
        )

        self.fields['assigned_to'].required = False
        self.fields['assigned_to'].empty_label = 'انتخاب پشتیبان'        