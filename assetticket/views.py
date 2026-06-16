from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import CustomUser,InventoryItem,AssetType,Asset,Assignment,RepairTicket
from .serializers import UserSerializer,InventorySerializer,AssetTypeSerializer,AssetSerializer,AssignmentSerislizer,RepairTicketSerializer
from django.contrib.auth import authenticate,login
from rest_framework.decorators import action
from rest_framework.response import Response

from rest_framework_simplejwt.tokens import RefreshToken

class UserViewSet(ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

    @action(detail=False,methods=['POST'])
    def login_user(self,request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username,password=password)

        if user is not None:
            
            refresh = RefreshToken.for_user(user)

            return Response({
                "massage":"Login successful",
                "access":str(refresh.access_token),
                "refresh":str(refresh),
                "role":user.role,
                "username":user.username,
                "id":user.id
            })
        return Response({
            "massage":"Login failed"
        },status=400)


class InventoryViewSet(ModelViewSet):
    queryset = InventoryItem.objects.all()
    serializer_class = InventorySerializer

class AssetTypeViewSet(ModelViewSet):
    queryset = AssetType.objects.all()
    serializer_class = AssetTypeSerializer

class AssetViewset(ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer

class AssignmentViewset(ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerislizer

    def get_queryset(self):
        username = self.request.query_params.get('username')

        if username:
            return Assignment.objects.filter(
                employee__username=username
            )
        return super().get_queryset()
    
class RepairTicketViewset(ModelViewSet):
    queryset = RepairTicket.objects.all()
    serializer_class = RepairTicketSerializer