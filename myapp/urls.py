from django.urls import path
from . import views
app_name ='myapp'
urlpatterns = [
    path('', views.index, name = 'index'),
    path('add/', views.item_form),
    path('<int:id>', views.details, name = 'detail'),
    path('Update/<int:id>', views.update_item, name = 'update'),
    path('delete/<int:id>', views.delete_item, name = 'delete')
]