from django.shortcuts import render
import requests

# Create your views here.
def index(request):

    city= request.GET.get('city')
    api_key='ca46185319ac15884cb5d79869138eb3'
    api_url= f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'
    print(api_url)
    api=requests.get(api_url).json()
    temperature=api['main'] ['temp']
    country=api['sys']['country']
    city=api['name']

    return render(request,'index.html',{'temperature':temperature, 'country':country,'city':city})
