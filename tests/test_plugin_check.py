from unittest import mock

import octoprint_swapxyz


def test_supported_octoprint_loads():
    with mock.patch.object(
        octoprint_swapxyz, "is_octoprint_compatible", return_value=True
    ):
        assert octoprint_swapxyz.__plugin_check__() is True


def test_old_octoprint_is_rejected(caplog):
    with (
        mock.patch.object(
            octoprint_swapxyz, "is_octoprint_compatible", return_value=False
        ),
        mock.patch.object(
            octoprint_swapxyz, "get_octoprint_version_string", return_value="1.10.2"
        ),
    ):
        assert octoprint_swapxyz.__plugin_check__() is False
    assert "requires OctoPrint >=1.11.8" in caplog.text
    assert "1.10.2" in caplog.text
