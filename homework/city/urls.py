from django.urls import path
from.import views

urlpatterns = [
    path('',views.home,name='home'),
    path('news/',views.city_news,name='City news'),
    path('management/',views.city_mayors,name='City mayors'),
    path('story/',views.facts,name='Facts about the city'),
    path('contact/',views.contact,name='Contact numbers of city services'),
    path('history/',views.history,name='History city'),
    path('history/people/',views.people,name='Heroes of the city'),
    path('history/photos/',views.photos,name='History photos  of the city'),

]