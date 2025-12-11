from django.shortcuts import render,redirect
# from django.http import HttpResponse
from django.urls import reverse
from urllib.parse import urlencode
from django.http import  HttpResponse
from django.http import JsonResponse


# Create your views here.
def home(req):
    return HttpResponse("Hello")

def my_render(req):
    # return render(req,'landing.html')
    data = {'name':'prachi', 'age':21, 'quali': 'MBA'}
    return render (req, 'landing.html',data)


def my_redirect1(req):
    return redirect("https://www.facebook.com") 


def my_redirect2(req):
    # return HttpResponse("Hello I Am PRACHI This is my New Website")
    x=reverse('my_redirect3')
    data=urlencode({'name':"prachi",'age':21})
    return redirect(f'{x}?{data}')

def my_redirect3(req):
    n=req.GET.get('name')
    a=req.GET.get('age')
    print(n,a)
    return render(req,'redirectdata.html',{'x':n,'y':a}) 
    # return HttpResponse("hello this is my page")

def my_jsonresponse(req):
    # data = {'x': True, "y": False,'''z''':None,'name': "Prachi"}
            # data = "string is serializable"
            # data = ["python"]
            # data = "10.5+5j"
            # data = ('python')
            data = {'language': 'python'}
            return JsonResponse (data, safe=False)

                