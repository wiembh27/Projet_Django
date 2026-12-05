from rest_framework import serializers

from .models import Vehicule


class VehiculeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicule
        fields = (
            "immatriculation",
            "capacite_kg",
            "disponibilite",
            "type_vehicule",
            "entreprise",
        )
        read_only_fields = ("created_at", "updated_at")