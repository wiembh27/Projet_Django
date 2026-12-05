from rest_framework import viewsets

from .models import Vehicule
from .serializers import VehiculeSerializer


class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = Vehicule.objects.filter(disponibilite=True)
    serializer_class = VehiculeSerializer
    filterset_fields = ("type_vehicule","capacite_kg")