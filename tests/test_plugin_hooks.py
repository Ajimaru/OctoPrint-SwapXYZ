"""Plugin hooks and loader wiring that OctoPrint calls outside of jogging."""

import octoprint_swapxyz
from octoprint_swapxyz import SwapXYZPlugin


class FakeSettings:
    def get_boolean(self, path):
        return path == ["swap"]


class FakePrinter:
    """Records what reaches the printer's jog, like a connection would receive it."""

    def __init__(self):
        self.calls = []

    def jog(self, axes, relative=True, speed=None, tags=None):
        self.calls.append((axes, relative, speed, tags))


def make_plugin():
    plugin = SwapXYZPlugin.__new__(SwapXYZPlugin)
    plugin._settings = FakeSettings()
    plugin._printer = FakePrinter()
    return plugin


def test_enable_and_disable_hooks_do_nothing():
    plugin = make_plugin()

    assert plugin.on_plugin_enabled() is None
    assert plugin.on_plugin_disabled() is None


def test_settings_defaults_swap_without_reversing():
    defaults = make_plugin().get_settings_defaults()

    assert defaults == {"reverse": {"X": False, "Y": False, "Z": False}, "swap": True}


def test_settings_template_uses_default_bindings():
    plugin = make_plugin()

    assert plugin.get_template_configs() == [
        {"type": "settings", "name": "Swap-XYZ", "custom_bindings": False}
    ]
    assert plugin.is_template_autoescaped() is True


def test_update_information_points_at_github_releases():
    plugin = make_plugin()
    plugin._plugin_version = "1.2.3"

    info = plugin.get_update_information()["swapxyz"]

    assert info["type"] == "github_release"
    assert (info["user"], info["repo"]) == ("Ajimaru", "OctoPrint-SwapXYZ")
    assert info["current"] == info["displayVersion"] == "1.2.3"
    assert info["stable_branch"]["branch"] == "main"
    # The pre-release channel needs its own key, or OctoPrint treats it as stable.
    assert info["prerelease_branches"][0]["branch"] != info["stable_branch"]["branch"]
    assert info["pip"].endswith("/archive/{target_version}.zip")


def test_startup_wraps_the_printer_jog():
    plugin = make_plugin()
    printer = plugin._printer

    plugin.on_startup("127.0.0.1", 5000)
    plugin._printer.jog({"x": 10})

    assert getattr(plugin._printer.jog, "swapxyz_wrapped", False)
    assert printer.calls == [({"y": 10}, True, None, None)]


def test_plugin_load_registers_implementation_and_update_hook():
    octoprint_swapxyz.__plugin_load__()

    implementation = octoprint_swapxyz.__plugin_implementation__
    hook = octoprint_swapxyz.__plugin_hooks__[
        "octoprint.plugin.softwareupdate.check_config"
    ]

    assert isinstance(implementation, SwapXYZPlugin)
    assert hook == implementation.get_update_information


def test_fake_printer_records_jogs():
    # Guards the helper the jog tests rely on.
    printer = FakePrinter()
    printer.jog({"x": 1}, relative=False, speed=100)

    assert printer.calls == [({"x": 1}, False, 100, None)]
