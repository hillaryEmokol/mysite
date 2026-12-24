from django.shortcuts import render
from django.http import HttpResponse
from .models import Item

# Create your views here.
def index(request):
    #getting data from the database
    Item_List = Item.objects.all()

    #creating a context
    context = {
        'item_list': Item_List
    }
    return render(request, "myapp/index.html",context)

def item(request):
    return HttpResponse("this is my items views")

def details(request, id):
    #getting item from the database
    item = Item.objects.get(id = id)

    #creating a context
    context = {
            'item': item
        }
    return render(request, "myapp/detail.html",context)