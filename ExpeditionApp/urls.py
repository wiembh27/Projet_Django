from django.urls import path
from . import views

app_name = 'expedition'

urlpatterns = [
    path('', views.listExpeditions, name='liste'),
    path('home/', views.home, name='home'),
    path('welcome/<str:name>/', views.welcome, name='welcome'),
    path('list/', views.listExpeditions, name='list'),

    path('ajouter/',
         views.ExpeditionCreateView.as_view(),
         name='ajouter'),

    path('details/<int:pk>/',
         views.detailsExpedition,
         name='details'),

    path('<str:reference>/modifier/',
         views.ExpeditionUpdateView.as_view(),
         name='modifier'),

    path('<str:reference>/supprimer/',
         views.ExpeditionDeleteView.as_view(),
         name='supprimer'),

    path('<str:reference>/',
         views.detail_expedition_reference,
         name='detail'),
]