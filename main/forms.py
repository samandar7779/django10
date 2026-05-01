from django import forms

from .models import Category, News

class NewsForm(forms.ModelForm):
    class Meta:
        model=News

        exclude=['views']
        widgets={
            'title':forms.TextInput(attrs={
                'placeholder':'Nomi',
                'class':'form-control',
            }),

            'text':forms.Textarea(attrs={

            'class':'form-control',
            }),


            'image': forms.FileInput(attrs={

                'class': 'form-control',
            }),
            'category': forms.Select(attrs={

                'class': 'form-control',
            }),

        }
        labels={
            'Title':'Mavzusi',
            'text':'Matni',

            'category':'Categoriyasi',

        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        exclude = ['category']
        widgets={
            'name':forms.TextInput(attrs={
                'placeholder':'Nomi',
                'class':'form-control',
            }),
        }
        labels={
            'name':'Nomi'}



