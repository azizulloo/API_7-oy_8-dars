from rest_framework import serializers

class CarSerializer(serializers.Serializer):
    car_name=serializers.CharField(max_length=50)
    year=serializers.IntegerField()
    price=serializers.DecimalField(max_digits=10, decimal_places=2)
    color=serializers.CharField(max_length=50)
    max_speed=serializers.IntegerField()
    engine=serializers.CharField(max_length=50)    
    
    brand_id=serializers.IntegerField()