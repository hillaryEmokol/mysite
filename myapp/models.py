from django.db import models

# Create your models here.

class Item(models.Model):

    def __str__(self):
        return self.item_name
       
    item_name = models.CharField(max_length =200)
    item_desc = models.CharField()
    item_price = models.IntegerField()
    item_image = models.CharField(max_length = 200, default = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQA56FtIYSF8exs7UgwKN4XsyqE22zX14tEm_qaKAAg5jwjGlIclvUmnKw&s=10")