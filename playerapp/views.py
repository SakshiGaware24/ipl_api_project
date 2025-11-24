from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import player
from .serializers import playerSerializer
import pickle
import os

# Create your views here.

@api_view(['GET'])
def get_all_players_api(request):
    
    db = player.objects.all()
    #print(db)

    serializer = playerSerializer(db, many=True)
    return Response(serializer.data, status=status.Http_200_OK)

   # # HTTP codes ---> 200 ,201, 300
    

@api_view(['POST'])
def insert_player_api(request):
        serializer = playerSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def insert_team_api(request):
        serializer = playerSerializer(data = request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_player_api(request, pk):
        
        try:
            obj = player.objects.get(pk=pk)
        
        except player.DoesNotExist:
              return Response({"error": "we are under maintance player not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = playerSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def partial_update_player_api(request, pk):
        
        obj = player.objects.get(pk=pk)
        
        serializer = playerSerializer(data = request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_player_api(request, pk):
        
        try:
            obj = player.objects.get(pk=pk)
        
        except player.DoesNotExist:
              return Response({"error": "we are under maintance player not found"}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response({"message": "player deleted successfully"}, status=status.HTTP_200_OK)

api_view(['GET'])
def get_one_player_api(request, pk):
        
        try:
            obj = player.objects.get(pk=pk)
        
        except player.DoesNotExist:
              return Response({"error": "we are under maintance player not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = playerSerializer(obj)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
       

