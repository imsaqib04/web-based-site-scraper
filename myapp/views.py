from django.shortcuts import render,redirect
from django.http import HttpResponseRedirect ,HttpResponse

import requests
from bs4 import BeautifulSoup

from .models import Link

# Create your views here.

# def home(request):
#     return HttpResponse("HEllo OKAY")


def scrape(request):
    
    if request.method=="POST":
        site = request.POST.get("site","")

        if not site:
            return HttpResponse("⚠ Please enter a URL before submitting.")
        
        if not site.startswith(("http://", "https://")):
            site = "http://" + site
        
        try:
            page = requests.get(site)
        except requests.exceptions.RequestException as e:
            return HttpResponse(f"please enter a valid url : {e}")

        soup = BeautifulSoup(page.text,'html.parser')

    # link_address = []

        for link  in soup.find_all('a'):    
            link_address= link.get('href')
            link_text = link.string
            Link.objects.create(address=link_address,name=link_text)
        return redirect('scrape')
        # return HttpResponseRedirect('/scrape/')
    else:
        data = Link.objects.all()

    return render (request,'myapp/result.html',{'data':data})

def clear(request):
    Link.objects.all().delete()
    return render(request,'myapp/result.html')
