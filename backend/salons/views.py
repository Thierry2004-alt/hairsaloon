from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Salon, Service, SalonPublication, HairstylePublication, Review
from .serializers import (
    SalonSerializer, ServiceSerializer, SalonPublicationSerializer,
    HairstylePublicationSerializer, ReviewSerializer
)

class SalonViewSet(viewsets.ModelViewSet):
    queryset = Salon.objects.all()
    serializer_class = SalonSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        manager_id = self.request.query_params.get('manager')
        if manager_id:
            return self.queryset.filter(manager_id=manager_id)
        hairdresser_id = self.request.query_params.get('hairdresser')
        if hairdresser_id:
            return self.queryset.filter(hairdressers__id=hairdresser_id)
        return self.queryset

    def perform_create(self, serializer):
        if 'manager' not in self.request.data:
            serializer.save(manager=self.request.user)
        else:
            serializer.save()

    @action(detail=True, methods=['post'])
    def add_hairdresser(self, request, pk=None):
        salon = self.get_object()
        hairdresser_id = request.data.get('hairdresser_id')
        if not hairdresser_id:
            return Response({'error': 'hairdresser_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            hairdresser = User.objects.get(id=hairdresser_id, role='hairdresser')
            salon.hairdressers.add(hairdresser)
            return Response({'status': 'added'})
        except User.DoesNotExist:
            return Response({'error': 'Hairdresser not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def remove_hairdresser(self, request, pk=None):
        salon = self.get_object()
        hairdresser_id = request.data.get('hairdresser_id')
        if not hairdresser_id:
            return Response({'error': 'hairdresser_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        salon.hairdressers.remove(hairdresser_id)
        return Response({'status': 'removed'})

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        salon_id = self.request.query_params.get('salon')
        if salon_id:
            return self.queryset.filter(salon_id=salon_id)
        return self.queryset

class SalonPublicationViewSet(viewsets.ModelViewSet):
    queryset = SalonPublication.objects.all()
    serializer_class = SalonPublicationSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        salon_id = self.request.query_params.get('salon')
        if salon_id:
            return self.queryset.filter(salon_id=salon_id)
        return self.queryset

class HairstylePublicationViewSet(viewsets.ModelViewSet):
    queryset = HairstylePublication.objects.select_related('salon', 'hairdresser').prefetch_related('salon__services')
    serializer_class = HairstylePublicationSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = self.queryset
        hairdresser_id = self.request.query_params.get('hairdresser')
        if hairdresser_id:
            qs = qs.filter(hairdresser_id=hairdresser_id)
        return qs

    def perform_create(self, serializer):
        serializer.save(hairdresser=self.request.user)

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        salon_id = self.request.query_params.get('salon')
        if salon_id:
            return self.queryset.filter(salon_id=salon_id)
        return self.queryset

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)
