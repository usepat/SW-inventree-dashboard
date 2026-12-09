"""A table that lists all devices, their installed firmware and the corresponding client"""

from plugin import InvenTreePlugin

from plugin.mixins import UrlsMixin, UserInterfaceMixin

from . import PLUGIN_VERSION


class PluginDeviceTable(UrlsMixin, UserInterfaceMixin, InvenTreePlugin):
    """PluginDeviceTable - custom InvenTree plugin."""

    # Plugin metadata
    TITLE = "My Custom Plugin DeviceTable"
    NAME = "PluginDeviceTable"
    SLUG = "my-custom-plugin-devicetable"
    DESCRIPTION = "A table that lists all devices, their installed firmware and the corresponding client"
    VERSION = PLUGIN_VERSION

    # Additional project information
    AUTHOR = "David Wild"

    LICENSE = "MIT"

    # Optionally specify supported InvenTree versions
    # MIN_VERSION = '0.18.0'
    # MAX_VERSION = '2.0.0'

    # Render custom UI elements to the plugin settings page
    ADMIN_SOURCE = "Settings.js:RenderPluginSettings"

    # Custom URL endpoints (from UrlsMixin)
    # Ref: https://docs.inventree.org/en/latest/plugins/mixins/urls/
    def setup_urls(self):
        """Configure custom URL endpoints for this plugin."""
        from django.urls import path

        from .views import ExampleView

        return [
            # Provide path to a simple custom view - replace this with your own views
            path("example/", ExampleView.as_view(), name="example-view"),
        ]

    # User interface elements (from UserInterfaceMixin)
    # Ref: https://docs.inventree.org/en/latest/plugins/mixins/ui/

    # Custom UI panels
    def get_ui_panels(self, request, context: dict, **kwargs):
        """Return a list of custom panels to be rendered in the InvenTree user interface."""

        panels = []

        # Only display this panel for the 'part' target
        if context.get("target_model") == "part":
            panels.append({
                "key": "my-custom-plugin-devicetable-panel",
                "title": "My Custom Plugin DeviceTable",
                "description": "Custom panel description",
                "icon": "ti:mood-smile:outline",
                "source": self.plugin_static_file(
                    "Panel.js:RenderPluginDeviceTablePanel"
                ),
                "context": {
                    # Provide additional context data to the panel'foo': 'bar'
                },
            })

        return panels

    # Custom dashboard items
    def get_ui_dashboard_items(self, request, context: dict, **kwargs):
        """Return a list of custom dashboard items to be rendered in the InvenTree user interface."""

        # Example: only display for 'staff' users
        if not request.user or not request.user.is_staff:
            return []

        items = []

        items.append({
            "key": "my-custom-plugin-devicetable-dashboard",
            "title": "My Custom Plugin DeviceTable Dashboard Item",
            "description": "Custom dashboard item",
            "icon": "ti:dashboard:outline",
            "source": self.plugin_static_file(
                "Dashboard.js:RenderPluginDeviceTableDashboardItem"
            ),
            "context": {
                # Provide additional context data to the dashboard item'bar': 'foo'
            },
        })

        return items

    def get_ui_spotlight_actions(self, request, context, **kwargs):
        """Return a list of custom spotlight actions to be made available."""
        return [
            {
                "key": "sample-spotlight-action",
                "title": "Hello Action",
                "description": "Hello from PluginDeviceTable",
                "icon": "ti:heart-handshake:outline",
                "source": self.plugin_static_file(
                    "Spotlight.js:PluginDeviceTableSpotlightAction"
                ),
            }
        ]
