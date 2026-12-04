import pytest

from octoprint_swapxyz import SwapXYZPlugin


class FakeSettings:
    def __init__(self, values):
        self.values = values

    def get_boolean(self, path):
        node = self.values
        for key in path:
            node = node[key]
        return bool(node)


class FakePrinter:
    """Records what reaches the printer's jog, like a connection would receive it."""

    def __init__(self):
        self.calls = []

    def jog(self, axes, relative=True, speed=None, tags=None, *args, **kwargs):
        self.calls.append((axes, relative, speed, tags))


def make_plugin(swap=True, reverse=None):
    plugin = SwapXYZPlugin.__new__(SwapXYZPlugin)
    plugin._settings = FakeSettings(
        {
            "swap": swap,
            "reverse": {"X": False, "Y": False, "Z": False, **(reverse or {})},
        }
    )
    plugin._printer = FakePrinter()
    return plugin


@pytest.mark.parametrize(
    ("swap", "reverse", "axes", "expected"),
    [
        (True, None, {"x": 10}, {"y": 10}),
        (True, None, {"y": 10}, {"x": 10}),
        (False, None, {"x": 10}, {"x": 10}),
        (False, None, {"y": 10}, {"y": 10}),
        # The reverse option follows the axis that moves, not the button that was pressed.
        (True, {"Y": True}, {"x": 10}, {"y": -10}),
        (True, {"Y": True}, {"x": -10}, {"y": 10}),
        (True, {"X": True}, {"y": 10}, {"x": -10}),
        (False, {"Y": True}, {"y": 10}, {"y": -10}),
        (False, {"Y": True}, {"y": -10}, {"y": 10}),
        (True, {"Z": True}, {"z": 10}, {"z": -10}),
        (False, {"Z": True}, {"z": -10}, {"z": 10}),
        # Several axes in one jog are each mapped.
        (True, {"X": True}, {"x": 5, "y": 3}, {"y": 5, "x": -3}),
    ],
)
def test_transform_jog(swap, reverse, axes, expected):
    assert make_plugin(swap=swap, reverse=reverse).transform_jog(axes) == expected


def test_z_is_never_swapped():
    assert make_plugin(swap=True).transform_jog({"z": 5}) == {"z": 5}


def test_reverse_of_original_axis_is_ignored_while_swapping():
    plugin = make_plugin(swap=True, reverse={"X": True})
    assert plugin.transform_jog({"x": 10}) == {"y": 10}


def test_absolute_targets_are_swapped_but_not_negated():
    plugin = make_plugin(swap=True, reverse={"Y": True})
    assert plugin.transform_jog({"x": 100}, relative=False) == {"y": 100}


def test_wrapped_jog_passes_the_transformed_axes_on():
    plugin = make_plugin(swap=True, reverse={"Y": True})
    printer = plugin._printer
    plugin.wrap_printer_jog()
    printer.jog({"x": 10}, relative=True, speed=3000, tags={"source:api"})
    assert printer.calls == [({"y": -10}, True, 3000, {"source:api"})]


def test_wrapped_jog_reads_relative_from_positional_arguments():
    plugin = make_plugin(swap=True, reverse={"Y": True})
    printer = plugin._printer
    plugin.wrap_printer_jog()
    printer.jog({"x": 50}, False)
    assert printer.calls == [({"y": 50}, False, None, None)]


def test_settings_apply_to_the_next_jog_without_rewrapping():
    plugin = make_plugin(swap=False)
    printer = plugin._printer
    plugin.wrap_printer_jog()
    plugin._settings.values["swap"] = True
    printer.jog({"x": 1})
    assert printer.calls[-1][0] == {"y": 1}


def test_the_printer_is_wrapped_only_once():
    plugin = make_plugin(swap=True)
    printer = plugin._printer
    plugin.wrap_printer_jog()
    plugin.wrap_printer_jog()
    printer.jog({"x": 1})
    assert printer.calls == [({"y": 1}, True, None, None)]


def test_non_dict_arguments_are_passed_through():
    plugin = make_plugin(swap=True)
    printer = plugin._printer
    plugin.wrap_printer_jog()
    printer.jog("x", 10)
    assert printer.calls == [("x", 10, None, None)]
