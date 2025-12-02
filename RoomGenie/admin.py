from django.contrib import admin
from . models import studentregister,parentregister,Rooms,VisitorRequest
admin.site.register(studentregister)
admin.site.register(parentregister)
admin.site.register(Rooms)
admin.site.register(VisitorRequest)