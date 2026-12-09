
from django.shortcuts import render


def home(request):
    regions = [
        {'name': 'Asia', 'slug': 'asia'},
        {'name': 'Africa', 'slug': 'africa'},
        {'name': 'Europe', 'slug': 'europe'},
        {'name': 'North America', 'slug': 'north-america'},
        {'name': 'South America', 'slug': 'south-america'},
        {'name': 'Oceania', 'slug': 'oceania'},
    ]

    return render(request, 'home.html', {
        'regions': regions,
    })
