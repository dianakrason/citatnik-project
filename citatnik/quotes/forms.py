import re
from django import forms
from .models import Quote
from django.core.exceptions import ValidationError

class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['text', 'source_type', 'source_name', 'weight']
        labels = {
            'text': 'Текст цитаты',
            'source_type': 'Тип источника',
            'source_name': 'Название источника', 
            'weight': 'Вес'
        }

    def clean_text(self): # проверка на дубликаты (+игнор знаков\регистров)
        text = self.cleaned_data['text']
        
        clean_text = re.sub(r'[^\w\s]', '', text.lower())
        
        for existing_quote in Quote.objects.all():
            existing_clean = re.sub(r'[^\w\s]', '', existing_quote.text.lower())
            
            if clean_text == existing_clean:
                raise ValidationError('Такая цитата уже существует!')
        
        return text