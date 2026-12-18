"""API views for the PluginDeviceTable plugin."""

from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import DeviceSerializer


class DeviceListView(APIView):
    """Return device information as JSON."""

    permission_classes = [permissions.IsAuthenticated]

    TEMPLATE_NAME = "IO-sonicamp-2 [dedicated template]"

    @classmethod
    def _get_test_value(cls, stock_item, test_name):
        results = stock_item.test_results.select_related("template").order_by("-pk")

        for result in results:
            template = result.template

            if template is None:
                continue

            if template.test_name == test_name:
                value = result.value.strip() if result.value else None
                return value or None

        return None

    @classmethod
    def _sales_order(cls, stock_item):
        parent = stock_item

        visited = set()

        while parent is not None and parent.pk not in visited:
            visited.add(parent.pk)

            if parent.sales_order_id:
                return parent.sales_order

            parent = parent.belongs_to

        return None

    def get(self, request, *args, **kwargs):
        """Build and return the device JSON data."""
        from part.models import Part
        from stock.models import StockItem

        templates = Part.objects.filter(name=self.TEMPLATE_NAME)

        variant_ids = set()
        for template in templates:
            variant_ids.update(
                template.get_descendants(include_self=True).values_list("pk", flat=True)
            )

        stock_items = (
            StockItem.objects.filter(part_id__in=variant_ids, serial__isnull=False)
            .exclude(serial="")
            .select_related(
                "part", "sales_order", "belongs_to", "belongs_to__sales_order"
            )
            .prefetch_related("test_results__template")
        )

        devices = []

        for stock_item in stock_items:
            sales_order = self._sales_order(stock_item)

            devices.append({
                "device_snr": str(stock_item.serial).strip(),
                "stock_item_id": stock_item.pk,
                "customer_ref": sales_order.customer_reference if sales_order else None,
                "customer_id": sales_order.customer_id if sales_order else None,
                "sales_order_ref": sales_order.reference if sales_order else None,
                "sales_order_id": sales_order.pk if sales_order else None,
                "firmware_boot": self._get_test_value(
                    stock_item, "firmware_bootloader"
                ),
                "firmware_app": self._get_test_value(stock_item, "firmware_app"),
                "config": self._get_test_value(stock_item, "configuration"),
            })

        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data, status=200)
