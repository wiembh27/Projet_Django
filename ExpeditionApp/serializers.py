from rest_framework import serializers

from .models import Expedition


class ExpeditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expedition
        fields = (
            "date_souhaitee",
            "ville_depart",
            "ville_arrivee",
            "poids_kg",
            "description",
            "statut",
            "entreprise",
        )
        read_only_fields = ("reference", "created_at", "updated_at")