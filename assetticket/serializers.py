from rest_framework import serializers
from .models import CustomUser,InventoryItem,AssetType,Asset,Assignment,RepairTicket

class UserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only = True)
    class Meta:
        model = CustomUser
        fields = ['id','username','email','password','number','role','salary']


    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            number =validated_data['number'],
            role = validated_data['role'],
            salary = validated_data['salary']
        )
        return user
    
class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryItem
        fields = '__all__'

class AssetTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssetType
        fields = '__all__'

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset
        fields = '__all__'

class AssignmentSerislizer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'

class RepairTicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepairTicket
        fields = '__all__'

