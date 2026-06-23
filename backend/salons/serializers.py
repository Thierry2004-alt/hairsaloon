from rest_framework import serializers
from .models import Salon, Service, SalonPublication, HairstylePublication, Review
from users.serializers import UserSerializer

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class SalonPublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalonPublication
        fields = '__all__'

class HairstylePublicationSerializer(serializers.ModelSerializer):
    hairdresser_details = UserSerializer(source='hairdresser', read_only=True)
    salon_details = serializers.SerializerMethodField()

    class Meta:
        model = HairstylePublication
        fields = ('id', 'hairdresser', 'hairdresser_details', 'salon', 'salon_details', 'title', 'description', 'media_url', 'created_at', 'updated_at')

    def get_salon_details(self, obj):
        try:
            salon = obj.salon
            if salon:
                services = salon.services.all()
                return {
                    'id': salon.id,
                    'name': salon.name,
                    'address': salon.address,
                    'image_url': salon.image_url,
                    'services': [
                        {
                            'id': s.id,
                            'name': s.name,
                            'category': s.category,
                        }
                        for s in services
                    ],
                }
        except Exception:
            pass
        return None

class ReviewSerializer(serializers.ModelSerializer):
    client_details = UserSerializer(source='client', read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'salon', 'client', 'client_details', 'rating', 'comment', 'created_at')

class SalonSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    publications = SalonPublicationSerializer(many=True, read_only=True)
    hairstyle_publications = HairstylePublicationSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    manager_details = UserSerializer(source='manager', read_only=True)
    hairdressers = UserSerializer(many=True, read_only=True)

    class Meta:
        model = Salon
        fields = (
            'id', 'name', 'description', 'address', 'phone_number',
            'email', 'image_url', 'video_url', 'latitude', 'longitude',
            'manager', 'manager_details', 'hairdressers', 'services',
            'publications', 'hairstyle_publications', 'reviews'
        )
