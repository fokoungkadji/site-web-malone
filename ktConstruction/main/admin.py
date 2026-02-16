from django.contrib import admin
from .models import *

class Message_UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message','date_send')
    search_fields = ['name', ]


nom='KT CONSTRUCTION SARL'
admin.site.site_title=nom
admin.site.site_header=nom
admin.site.index_title=nom

admin.site.register(Message_User,Message_UserAdmin)


