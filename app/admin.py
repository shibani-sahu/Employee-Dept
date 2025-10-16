from django.contrib import admin

#username=shiba
#password=shiba
# Register your models here.
from app.models import *

admin.site.register(Dept)
admin.site.register(Emp)