from django.urls import path,include
from rest_framework.routers import DefaultRouter

from .views import UserViewSet,InventoryViewSet,AssetTypeViewSet,AssetViewset,AssignmentViewset,RepairTicketViewset
router = DefaultRouter()

router.register(r'users',UserViewSet)
router.register(r'inventory',InventoryViewSet)
router.register(r'assettype',AssetTypeViewSet)
router.register(r'asset',AssetViewset)
router.register(r'assign',AssignmentViewset)
router.register(r'ticket',RepairTicketViewset)

urlpatterns = [
    path('',include(router.urls)),
]