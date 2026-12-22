from django.shortcuts import render
from django.http import HttpResponse
from .models import Item

# Create your views here.
def index(request):
    Item_List = Item.objects.all()
    context = {
        'item_list': Item_List
    }
    return render(request, "myapp/index.html",context)

def item(request):
    return HttpResponse("this is my items views")

def details(request, id):
    return HttpResponse(f'these are the details for item with id of {id} ')