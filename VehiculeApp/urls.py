from django.urls import path
from . import views

app_name = 'vehicules'

urlpatterns = [
    path('', views.liste_vehicules, name='liste'),

    path('mes-vehicules/',
         views.MesVehiculesView.as_view(),
         name='mes_vehicules'),

    path('ajouter/',
         views.VehiculeCreateView.as_view(),
         name='ajouter'),

    path('<int:pk>/',
         views.detail_vehicule,
         name='detail'),

    path('<int:pk>/modifier/',
         views.VehiculeUpdateView.as_view(),
         name='modifier'),

    path('<int:pk>/supprimer/',
         views.VehiculeDeleteView.as_view(),
         name='supprimer'),
]