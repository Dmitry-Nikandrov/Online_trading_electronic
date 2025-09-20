from rest_framework.routers import DefaultRouter

from .apps import SalesConfig
from .views import SupplyNetViewSet

app_name = SalesConfig.name

router = DefaultRouter()
router.register(r"suppliers", SupplyNetViewSet, basename="suppliers")

urlpatterns = [] + router.urls
