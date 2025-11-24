from django.shortcuts import render
import requests

def home(request):
    city = request.GET.get('city', '')  # default city

    #api_key = "YOUR_API_KEY"  # apna OpenWeather API key daalo
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=dcefaae3054884263cc2a35f432d7564"

    data = requests.get(url).json()
    print(city)
    if city == "":
            return render(request, "home.html", {
                "error": "enter city name.", 
                # "city": "N/A",
                "temp": 0,
                "humidity": 0,
                "wind": 0,
                "description": "N/A",
                "icon": "01d",   # default icon so page not break
            })
    elif  data.get("cod") != 200:
        return render(request, "home.html", {
            "error":"city not found .",
            # "city": "",
            "temp": 0,
            "humidity": 0,
            "wind": 0,
            "description": "N/A",
            "icon": "01d",           
        })
        # ✔ Valid city → correct values
    payload = {
            "city": data['name'],
            "temp": data['main']['temp'],
            "humidity": data['main']['humidity'],
            "wind": data['wind']['speed'],
            "description": data['weather'][0]['description'].title(),
            "icon": data['weather'][0]['icon']
        }

    return render(request, "home.html", payload)

    # return render(request, "home.html")
    # return render(request, "home.html")