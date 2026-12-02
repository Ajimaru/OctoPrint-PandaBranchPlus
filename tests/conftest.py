"""Test bootstrap helpers.

Unit tests run outside a real OctoPrint runtime. This file provides minimal
module stubs so importing the plugin package does not require OctoPrint or
Flask to be installed.
"""

import sys
import types


def _ensure_module(name):
    mod = sys.modules.get(name)
    if mod is None:
        mod = types.ModuleType(name)
        sys.modules[name] = mod
    return mod


# Minimal Flask stub (only needed so import succeeds).
_ensure_module("flask")


# Minimal OctoPrint module tree for class definitions in __init__.py.
octoprint = _ensure_module("octoprint")
plugin = _ensure_module("octoprint.plugin")
printer = _ensure_module("octoprint.printer")
filemanager = _ensure_module("octoprint.filemanager")
access = _ensure_module("octoprint.access")
permissions = _ensure_module("octoprint.access.permissions")
events = _ensure_module("octoprint.events")


class _SettingsPlugin:
    pass


class _AssetPlugin:
    pass


class _TemplatePlugin:
    pass


class _StartupPlugin:
    pass


class _EventHandlerPlugin:
    pass


class _SimpleApiPlugin:
    pass


class _PrinterCallback:
    pass


plugin.SettingsPlugin = _SettingsPlugin
plugin.AssetPlugin = _AssetPlugin
plugin.TemplatePlugin = _TemplatePlugin
plugin.StartupPlugin = _StartupPlugin
plugin.EventHandlerPlugin = _EventHandlerPlugin
plugin.SimpleApiPlugin = _SimpleApiPlugin
printer.PrinterCallback = _PrinterCallback
permissions.Permissions = object()


class _Events:
    PRINTER_STATE_CHANGED = "PRINTER_STATE_CHANGED"
    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    PRINT_FAILED = "PRINT_FAILED"


events.Events = _Events


# Wire parent/child references used by attribute access.
octoprint.plugin = plugin
octoprint.printer = printer
octoprint.filemanager = filemanager
octoprint.access = access
access.permissions = permissions
octoprint.events = events
