from django.contrib import admin
from .models import User, Project, Error, Error_Line

# Register your models here.
admin.site.register(User)
admin.site.register(Project)
admin.site.register(Error)
admin.site.register(Error_Line)