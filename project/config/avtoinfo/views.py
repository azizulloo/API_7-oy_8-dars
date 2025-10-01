from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status

from .models import Car
from .serializers import CarSerializer

# Create your views here.

class CarApiView(APIView):
    def get(self, request:Request, pk: int=None):
        if not pk:
            cars=Car.objects.all()
            serializer=CarSerializer(cars, many=True)
            return Response(serializer.data)
        else:
            try:
                car=Car.objects.get(pk=pk)
                serializer=CarSerializer(car)
                return Response(serializer.data)
            except Exception as e:
                return Response({"message: Car not found"}, status=status.HTTP_404_NOT_FOUND)
            
        
        
        def post(self, request: Request):
            serializer = CarSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)  
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
