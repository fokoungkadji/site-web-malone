from django import template
from django.template.defaultfilters import stringfilter
from datetime import datetime
from django.utils import timezone

register = template.Library()



@register.filter("filter_selected")
@stringfilter
def filter_selected(value, selected_type):
    return selected_type if selected_type != value else "uk-active"

@register.inclusion_tag('main/component/category_links.html')
def display_categories_in_navbar():
    from services.models import Category  
    return {
        'categories': Category.objects.all()
    }

@register.inclusion_tag('main/component/service_links.html')
def display_services_in_footer():
    from services.models import Service 
    return {
        'services': Service.objects.all()
    }