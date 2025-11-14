from django import forms

from tasks.models import Task


class CreateTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'
        class_html = 'block w-full rounded-md border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-700 text-slate-900 dark:text-slate-100 shadow-sm focus:border-primary focus:ring-primary sm:text-sm'

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': class_html,
                    'placeholder': 'Ex.: Varrer a casa',
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'class': class_html,
                    'placeholder': 'Adicione uma descrição detalhada da tarefa',
                    'rows': 4,
                }
            ),
            'date_limit': forms.DateInput(
                attrs={
                    'class': class_html,
                    'type': 'date',
                }
            ),
            'assigned_to': forms.Select(
                attrs={
                    'class': class_html,
                }
            ),
            'status': forms.Select(
                attrs={
                    'class': class_html,
                }
            ),
            'priority': forms.Select(
                attrs={
                    'class': class_html,
                }
            ),
        }
