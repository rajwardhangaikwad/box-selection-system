from decimal import Decimal

from .models import Box


def calculate_order_weight(order):
    total_weight = Decimal("0")

    for item in order.items.select_related("product"):
        total_weight += item.product.weight * item.quantity

    return total_weight


def calculate_product_volume(product):
    return (
        product.length
        * product.width
        * product.height
    )


def calculate_order_volume(order):
    total_volume = Decimal("0")

    for item in order.items.select_related("product"):
        product_volume = calculate_product_volume(item.product)

        total_volume += product_volume * item.quantity

    return total_volume


def calculate_box_volume(box):
    return (
        box.internal_length
        * box.internal_width
        * box.internal_height
    )


def product_fits_in_box(product, box):
    product_dimensions = [
        product.length,
        product.width,
        product.height,
    ]

    box_dimensions = [
        box.internal_length,
        box.internal_width,
        box.internal_height,
    ]

    # Sorting dimensions allows the product
    # to be considered in different orientations.
    product_dimensions.sort()
    box_dimensions.sort()

    return all(
        product_dimension <= box_dimension
        for product_dimension, box_dimension
        in zip(product_dimensions, box_dimensions)
    )


def order_fits_in_box(order, box):
    # First check whether every individual product
    # can fit inside the box.
    for item in order.items.select_related("product"):
        if not product_fits_in_box(item.product, box):
            return False

    # Then check whether the total product volume
    # can fit within the internal volume of the box.
    order_volume = calculate_order_volume(order)
    box_volume = calculate_box_volume(box)

    return order_volume <= box_volume


def get_suitable_boxes(order):
    total_weight = calculate_order_weight(order)

    suitable_boxes = []

    for box in Box.objects.all():

        # Weight constraint
        if total_weight > box.max_weight:
            continue

        # Dimension + volume constraints
        if not order_fits_in_box(order, box):
            continue

        suitable_boxes.append(box)

    return suitable_boxes


def recommend_box(order):
    suitable_boxes = get_suitable_boxes(order)

    if not suitable_boxes:
        return None

    # Lowest cost is the primary selection criterion.
    # Internal volume is used as a tie-breaker.
    suitable_boxes.sort(
        key=lambda box: (
            box.cost,
            calculate_box_volume(box),
        )
    )

    return suitable_boxes[0]