"""API serializers for the PluginDeviceTable plugin.

In practice, you would define your custom serializers here.

Ref: https://www.django-rest-framework.org/api-guide/serializers/
"""

from rest_framework import serializers


class DeviceSerializer(serializers.Serializer):
    class Meta:
        """Meta options for this serializer."""

        fields = [
            "device_snr",
            "customer_ref",
            "sales_order_ref",
            "firmware_boot",
            "firmware_app",
            "config",
        ]

    device_snr = serializers.CharField(
        max_length=32,
        required=True,
        allow_null=False,
        label="Device Serial Number",
        help_text="A text field containing the device serial number",
    )

    sales_order_ref = serializers.CharField(
        max_length=32,
        required=False,
        allow_null=True,
        default=None,
        label="Sales order reference",
        help_text="The sales order to what the device belongs to",
    )

    customer_ref = serializers.CharField(
        max_length=32,
        required=False,
        allow_null=True,
        default=None,
        label="Customer reference",
        help_text="The customer that purchased the device",
    )

    firmware_boot = serializers.CharField(
        max_length=32,
        required=False,
        allow_null=True,
        default=None,
        label="Bootloader firmware",
        help_text="Reference to the bootloader firmware that is flashed",
    )

    firmware_app = serializers.CharField(
        max_length=32,
        required=False,
        allow_null=True,
        default=None,
        label="Application firmware",
        help_text="Reference to the application firmware that is flashed",
    )

    config = serializers.CharField(
        max_length=32,
        required=False,
        allow_null=True,
        default=None,
        label="Configuration file",
        help_text="Link to the config file, that was used",
    )
