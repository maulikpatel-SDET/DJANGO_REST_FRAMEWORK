from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Student)
admin.site.register(Caregory)
admin.site.register(Book)
admin.site.register(CustomUser)
admin.site.register(Todo)

