from django.urls import path
from .views import *



app_name = "services"

urlpatterns = [
    path('services/<int:id>/', service_for_cat, name='service_for_cat'),
    path('realisation/',realisations,name='realisation'),
    # path('privacy_policy/',privacy_policy, name='privacy_policy'),
    # path('legal_mention/',legal_mention, name='legal_mention'),
]
