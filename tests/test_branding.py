"""Brand assets must be shipped inside the integration with transparent PNGs."""
from pathlib import Path

import pytest


@pytest.mark.parametrize(('name', 'size'), [('icon.png', 256), ('icon@2x.png', 512)])
def test_brand_icon(name, size):
    path = Path(__file__).resolve().parents[1] / 'custom_components/stundenplan24_week/brand' / name
    png = path.read_bytes()
    assert png[:8] == b'\x89PNG\r\n\x1a\n'
    assert int.from_bytes(png[16:20], 'big') == size
    assert int.from_bytes(png[20:24], 'big') == size
    assert png[25] == 6  # RGBA retains transparent corners on light and dark themes.
