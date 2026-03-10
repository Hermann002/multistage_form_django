from django.urls import path
from .views import ContactWizard

urlpatterns = [
    path('', ContactWizard.as_view(), name='contact'),
]