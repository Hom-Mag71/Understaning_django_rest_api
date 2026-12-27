from rest_framework import serializers

from todos import models

class TodoSerializers(serializers.ModelSerializer):
    class Meta:
        model = models.Todo
        fields = (
            "id",
            "title",
            "description",
        )
        

