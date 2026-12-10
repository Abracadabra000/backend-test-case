from django.db.models import Exists, OuterRef, Prefetch
from rest_framework.generics import ListAPIView

from .models import Food, FoodCategory
from .serializers import FoodListSerializer


class FoodListView(ListAPIView):
    serializer_class = FoodListSerializer
    pagination_class = None

    def get_queryset(self):
        published_foods = Food.objects.filter(is_publish=True)
        return FoodCategory.objects.filter(
            Exists(published_foods.filter(category_id=OuterRef("pk")))
        ).prefetch_related(
            Prefetch(
                "food",
                queryset=published_foods.order_by("pk"),
            )
        )
