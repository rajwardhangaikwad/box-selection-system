from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Box, Order, OrderItem, Product
from .services import (
    calculate_order_weight,
    calculate_product_volume,
    calculate_order_volume,
    get_suitable_boxes,
    recommend_box,
)


class BoxSelectionTests(TestCase):

    def setUp(self):
        self.laptop = Product.objects.create(
            name="Laptop",
            length=30,
            width=20,
            height=2,
            weight=2,
        )

        self.small_box = Box.objects.create(
            name="Small Box",
            internal_length=20,
            internal_width=15,
            internal_height=10,
            max_weight=2,
            cost=30,
        )

        self.medium_box = Box.objects.create(
            name="Medium Box",
            internal_length=40,
            internal_width=30,
            internal_height=20,
            max_weight=5,
            cost=50,
        )

        self.large_box = Box.objects.create(
            name="Large Box",
            internal_length=60,
            internal_width=40,
            internal_height=30,
            max_weight=10,
            cost=80,
        )

    def test_order_weight(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=1,
        )

        self.assertEqual(
            calculate_order_weight(order),
            Decimal("2"),
        )

    def test_small_box_rejected_when_weight_exceeded(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=2,
        )

        suitable_boxes = get_suitable_boxes(order)

        self.assertNotIn(
            self.small_box,
            suitable_boxes,
        )

    def test_medium_box_is_recommended(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=1,
        )

        recommended_box = recommend_box(order)

        self.assertEqual(
            recommended_box,
            self.medium_box,
        )

    def test_product_too_large_for_all_boxes(self):
        large_product = Product.objects.create(
            name="Large Machine",
            length=100,
            width=100,
            height=100,
            weight=1,
        )

        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=large_product,
            quantity=1,
        )

        recommended_box = recommend_box(order)

        self.assertIsNone(
            recommended_box,
        )

    def test_order_weight_respects_quantity(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=3,
        )

        total_weight = calculate_order_weight(order)

        self.assertEqual(
            total_weight,
            Decimal("6"),
        )

    def test_cheapest_suitable_box_is_selected(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=1,
        )

        recommended_box = recommend_box(order)

        self.assertEqual(
            recommended_box.cost,
            Decimal("50"),
        )

    def test_recommend_box_api(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=1,
        )

        response = self.client.get(
            reverse(
                "recommend-box",
                kwargs={"order_id": order.id},
            )
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        data = response.json()

        self.assertEqual(
            data["recommended_box"]["name"],
            "Medium Box",
        )

    def test_recommend_box_api_order_not_found(self):
        response = self.client.get(
            reverse(
                "recommend-box",
                kwargs={"order_id": 9999},
            )
        )

        self.assertEqual(
            response.status_code,
            404,
        )

    def test_product_rejects_negative_dimension(self):
        product = Product(
            name="Invalid Product",
            length=-10,
            width=20,
            height=5,
            weight=1,
        )

        with self.assertRaises(ValidationError):
            product.full_clean()

    def test_box_rejects_negative_cost(self):
        box = Box(
            name="Invalid Box",
            internal_length=20,
            internal_width=15,
            internal_height=10,
            max_weight=5,
            cost=-10,
        )

        with self.assertRaises(ValidationError):
            box.full_clean()

    def test_order_item_rejects_zero_quantity(self):
        order = Order.objects.create()

        order_item = OrderItem(
            order=order,
            product=self.laptop,
            quantity=0,
        )

        with self.assertRaises(ValidationError):
            order_item.full_clean()

    def test_product_volume_is_calculated_correctly(self):
        volume = calculate_product_volume(
            self.laptop,
        )

        self.assertEqual(
            volume,
            Decimal("1200"),
        )

    def test_order_volume_respects_quantity(self):
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=self.laptop,
            quantity=2,
        )

        total_volume = calculate_order_volume(
            order,
        )

        self.assertEqual(
            total_volume,
            Decimal("2400"),
        )

    def test_box_rejected_when_total_volume_is_too_large(self):
        product = Product.objects.create(
            name="Large Volume Product",
            length=20,
            width=10,
            height=10,
            weight=1,
        )

        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=2,
        )

        suitable_boxes = get_suitable_boxes(
            order,
        )

        self.assertNotIn(
            self.small_box,
            suitable_boxes,
        )