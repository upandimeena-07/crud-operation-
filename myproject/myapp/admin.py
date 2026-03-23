from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import collage

@admin.register(collage)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email')
    search_fields = ('name', 'email')
    list_filter = ('age',) 
