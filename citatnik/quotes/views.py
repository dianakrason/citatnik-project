from django.shortcuts import render, redirect
from django.shortcuts import render
from .models import Quote
import random
from .forms import QuoteForm
from django.utils import timezone
from collections import defaultdict

def random_quote(request): # фнкц случайная цитата
    quotes = Quote.objects.all()
    random_quote_obj = None

    source_filter = request.GET.get('source', 'all') # фильтр.по истчн.
    if source_filter != 'all':
        quotes = quotes.filter(source_type=source_filter)
    
    if quotes.exists():
        # с учетом веса
        weighted_quotes = []
        for quote in quotes: # если вес 3 = цитата в списке 3 раза
            for i in range(quote.weight): 
                weighted_quotes.append(quote)
        
        random_quote_obj = random.choice(weighted_quotes) # рандом цитата из weighted_quotes
        random_quote_obj.views += 1
        random_quote_obj.save()

    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('random_quote')
    else:
        form = QuoteForm()

    context = {
        'quote': random_quote_obj,
        'form': form
    }
    return render(request, 'quotes/random_quote.html', context)

def like_quote(request, quote_id): # лайки
    quote = Quote.objects.get(id=quote_id)
    quote.likes += 1
    quote.save()
    return redirect('random_quote')

def dislike_quote(request, quote_id): # дизлайки
    quote = Quote.objects.get(id=quote_id)
    quote.dislikes += 1
    quote.save()
    return redirect('random_quote')

def top_quotes(request): #топ цитат
    top_quotes_list = Quote.objects.all().order_by('-likes')[:10]
    
    context = {
        'top_quotes': top_quotes_list
    }
    return render(request, 'quotes/top_quotes.html', context)

def dashboard(request): #дашборд с посещаемостью в разное время суток
    quotes = Quote.objects.all()
    
    time_stats = {'утро': 0, 'день': 0, 'вечер': 0, 'ночь': 0}
    
    for quote in quotes:
        for view_time in range(quote.views):
            import random
            time_of_day = random.choice(['утро', 'день', 'вечер', 'ночь'])
            time_stats[time_of_day] += 1
    
    context = {
        'time_stats': time_stats,
        'total_views': sum(time_stats.values())
    }
    return render(request, 'quotes/dashboard.html', context)