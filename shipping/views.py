from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Order
from .services import (
    calculate_order_volume,
    calculate_order_weight,
    recommend_box,
)


def recommend_box_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    recommended_box = recommend_box(order)
    total_weight = calculate_order_weight(order)
    total_volume = calculate_order_volume(order)

    if recommended_box is None:
        return JsonResponse(
            {
                "order_id": order.id,
                "total_weight": str(total_weight),
                "total_volume": str(total_volume),
                "recommended_box": None,
                "message": "No suitable box found for this order.",
            },
            status=404,
        )

    return JsonResponse(
        {
            "order_id": order.id,
            "total_weight": str(total_weight),
            "total_volume": str(total_volume),
            "recommended_box": {
                "name": recommended_box.name,
                "cost": str(recommended_box.cost),
                "max_weight": str(recommended_box.max_weight),
            },
        }
    )