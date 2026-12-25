from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Item
from .form import ItemForm
# Create your views here.
def index(request):
    #getting data from the database
    Item_List = Item.objects.all()

    #creating a context
    context = {
        'item_list': Item_List
    }
    return render(request, "myapp/index.html",context)

def item_form(request):
    form = ItemForm(request.POST or None)
    if (request.method == "POST"):
        if(form.is_valid()):
            form.save()
            return redirect('myapp:index')
    context= {
        'form': form
    }

    return render(request, "myapp/item-form.html", context)

def details(request, id):
    #getting item from the database
    item = Item.objects.get(id = id)

    #creating a context
    context = {
            'item': item
        }
    return render(request, "myapp/detail.html",context)

def update_item(request,id):
    item = Item.objects.get(id =id)
    form = ItemForm(request.POST or None, instance = item)
    if form.is_valid():
        form.save()
        return redirect('myapp:index')
    context = {
        'form': form
    }
    return render(request, 'myapp/item-form.html', context)

def delete_item(request, id):
    item = Item.objects.get(id =id)
    form = ItemForm(request.POST or None, instance = item)
    if request.method == 'POST':
        item.delete()
        return redirect('myapp:index')
    context = {
        'form': form
    }
    return render(request, 'myapp/delete.html',context)
