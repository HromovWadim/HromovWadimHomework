from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse('''
    <h1>Home</h1>
    <ul>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/history/">History city</a></li>
    </ul>
    ''')


def city_news(request):
    return HttpResponse('''
    <h1>City News</h1>
    <ul><li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/history/">History city</a></li>
    <li><a href="/">Home</a></li>
    </ul>
    ''')


def city_mayors(request):
    return HttpResponse('''
    <h1>City Mayors</h1>
    <ul>
    <li><a href="/news/">City News</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/history/">History city</a></li>
    <li><a href="/">Home</a></li>
    </ul>
    ''')


def facts(request):
    return HttpResponse('''
    <h1>Facts about the city</h1>
    <ul>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/history/">History city</a></li>
    <li><a href="/">Home</a></li>
    </ul>''')


def contact(request):
    return HttpResponse('''
    <h1>Contact numbers of city services</h1>
    <ul>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/history/">History city</a></li>
    <li><a href="/">Home</a></li>
    </ul>
    ''')


def history(request):
    return HttpResponse('''
    <h1>History</h1>
    <ul>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/history/people/">Heroes of the city</a></li>
    <li><a href="/history/photos/">History photos  of the city</a></li>
    <li><a href="/">Home</a></li>
    </ul>
    
    ''')


def people(request):
    return HttpResponse('''
    <h1>Heroes of the city</h1>
    <ul>
    <li><a href="/history/">History city</a></li>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <li><a href="/">Home</a></li>
    </ul>
    ''')


def photos(request):
    return HttpResponse('''
    <h1>History photos  of the city</h1>
    <ul>
    <li><a href="/history/">History city</a></li>
    <li><a href="/news/">City News</a></li>
    <li><a href="/management/">City mayors</a></li>
    <li><a href="/story/">Facts about the city</a></li>
    <li><a href="/contact/">Contact numbers of city services</a></li>
    <ul><li><a href="/">Home</a></li>
    </ul>
    
    ''')