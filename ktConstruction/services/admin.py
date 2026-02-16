from django.contrib import admin
from .models import *

class ServiceAdmin(admin.ModelAdmin):

    list_display = ('name_serv', 'category', 'description_serv','image_serv', 'serv_created_at', 'serv_updated_at')
    search_fields = ['name_serv', ]

class RealisationAdmin(admin.ModelAdmin):

    list_display = ('name', 'description', 'image','illustration_video', 'date_real', 'created_at', 'updated_at')
    search_fields = ['name', ]

class CategoryAdmin(admin.ModelAdmin):

    list_display = ('name_cat', 'image_cat', 'description_cat')
    search_fields = ['name_cat', ]



admin.site.register(Service,ServiceAdmin)
admin.site.register(Realisation,RealisationAdmin)
admin.site.register(Category,CategoryAdmin)

