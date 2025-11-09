from django.urls import path
from . import views

urlpatterns = [
    path('<str:year>', views.whichYearByPosition, name="yearInString"),  # PRIMA stringhe
    path('<int:num>', views.whichYear),  # POI interi
]