"""OctoPrint-SwapXYZ: swap the X and Y axes and reverse any axis for manual jogs."""

import logging

import octoprint.plugin
from octoprint.util.version import get_octoprint_version_string, is_octoprint_compatible


# AssetPlugin does more than register the JS/CSS: OctoPrint only registers the
# static route (endpoint "plugin.swapxyz.static") for plugins implementing it.
# Without it the settings icon's url_for() raised a BuildError and the whole
# settings pane was replaced by an error (0.4.1).
class SwapXYZPlugin(
    octoprint.plugin.StartupPlugin,
    octoprint.plugin.SettingsPlugin,
    octoprint.plugin.AssetPlugin,
    octoprint.plugin.TemplatePlugin,
):
    """Plugin that swaps X/Y and reverses axes for every jog sent through OctoPrint."""

    config_version_key = "0.3.0"

    other = {"x": "y", "y": "x"}

    def on_plugin_enabled(self):
        """Called when the plugin is enabled; nothing to do."""
        pass

    def on_plugin_disabled(self):
        """Called when the plugin is disabled; nothing to do."""
        pass

    def get_update_information(self):
        """Provide the softwareupdate check configuration for this plugin."""
        return dict(
            swapxyz=dict(
                displayName="SwapXYZ",
                displayVersion=self._plugin_version,
                # version check: GitHub releases
                type="github_release",
                user="Ajimaru",
                repo="OctoPrint-SwapXYZ",
                current=self._plugin_version,
                # Pre-releases are offered only on the pre-release channel; its key must
                # differ from the stable branch, or OctoPrint treats the channel as
                # stable.
                stable_branch=dict(name="Stable", branch="main", commitish=["main"]),
                prerelease_branches=[
                    dict(
                        name="Pre-release",
                        branch="prerelease",
                        commitish=["main", "dev"],
                    )
                ],
                # update method: pip
                pip="https://github.com/Ajimaru/OctoPrint-SwapXYZ/archive/{target_version}.zip",  # noqa: E501
            )
        )

    def get_settings_defaults(self):
        """Return the default settings: swap X/Y on, no axis reversed."""
        return dict(
            reverse=dict(
                X=False,
                Y=False,
                Z=False,
            ),
            swap=True,
        )

    def get_assets(self):
        """Return the script and styles of the settings' help icons."""
        return dict(js=["js/settings_help.js"], css=["css/settings_help.css"])

    def get_template_configs(self):
        """Register the settings template with standard bindings."""
        return [
            dict(type="settings", name="Swap-XYZ", custom_bindings=False),
        ]

    def get_template_vars(self):
        """Expose the plugin version to the settings header."""
        return {"version": self._plugin_version}

    def is_template_autoescaped(self):
        """Enable autoescaping for the plugin's templates."""
        # Our template only renders translated text and static markup, so
        # autoescaping is safe. Required as of OctoPrint 2.1.0.
        return True

    def on_startup(self, host, port):
        """Wrap the printer's jog method once OctoPrint starts."""
        self.wrap_printer_jog()

    def wrap_printer_jog(self):
        """Route every jog through transform_jog.

        Wrapping the printer's jog instead of rewriting G-code makes swap and reverse work
        for every connection (serial, Moonraker, Bambu, ...) and every client that jogs.
        """
        original = self._printer.jog
        if getattr(original, "swapxyz_wrapped", False):
            return

        def jog(axes, *args, **kwargs):
            if isinstance(axes, dict):
                relative = args[0] if args else kwargs.get("relative", True)
                axes = self.transform_jog(axes, relative=relative)
            return original(axes, *args, **kwargs)

        jog.swapxyz_wrapped = True
        self._printer.jog = jog

    def transform_jog(self, axes, relative=True):
        """
        Return the jog's {axis: distance} with X and Y swapped and reversed axes flipped.

        Reversing follows the axis that moves after swapping and applies to relative jogs
        only; an absolute target position keeps its sign. Z is never swapped.
        """
        swap = self._settings.get_boolean(["swap"])
        result = {}
        for axis, distance in axes.items():
            target = axis.lower()
            if swap and target in self.other:
                target = self.other[target]
            if (
                relative
                and isinstance(distance, (int, float))
                and self._settings.get_boolean(["reverse", target.upper()])
            ):
                distance = -distance
            result[target] = distance
        return result


# Minimum OctoPrint, checked here instead of a pip requirement, which could
# upgrade the host's OctoPrint.
OCTOPRINT_COMPAT = ">=1.11.8"


def __plugin_check__():
    if is_octoprint_compatible(OCTOPRINT_COMPAT):
        return True
    logging.getLogger("octoprint.plugins.swapxyz").error(
        "SwapXYZ requires OctoPrint %s, but this is OctoPrint %s. "
        "The plugin will not be loaded. Please update OctoPrint.",
        OCTOPRINT_COMPAT,
        get_octoprint_version_string(),
    )
    return False


# OctoPrint only reads the package metadata's "Author", which pyproject.toml does not set.
__plugin_author__ = "Ajimaru, work based on Andy Castille"
__plugin_pythoncompat__ = ">=3.9,<3.16"


def __plugin_load__():
    global __plugin_implementation__
    __plugin_implementation__ = SwapXYZPlugin()

    global __plugin_hooks__
    __plugin_hooks__ = {
        "octoprint.plugin.softwareupdate.check_config": (
            __plugin_implementation__.get_update_information
        ),
    }
