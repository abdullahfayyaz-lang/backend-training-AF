from .models Calculations
from rest_framework import serializers
class calculationsSerailizer(serializers.ModelSerializer):
        class Meta:
        model = Calculations
        fields=(  #best practice
            "id",
            "expression",
            "result",
            "timestamp"
        )