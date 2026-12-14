"""Streamlit UI smoke test for all pages against committed UCI aggregates."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "Tổng quan",
    "Phân tích xu hướng",
    "Thiết bị tiêu thụ",
    "So sánh khu vực",
    "Dự báo thông minh",
    "Chất lượng dữ liệu",
    "Xuất dữ liệu & báo cáo",
]


def test_seven_pages_render_from_real_published_results():
    assert (ROOT / "results" / "uci" / "daily.csv").exists()
    app = AppTest.from_file(str(ROOT / "dashboard" / "app.py"), default_timeout=90)
    app.run()
    assert not app.exception, app.exception
    for page in PAGES:
        app.radio[0].set_value(page).run()
        assert not app.exception, f"Page {page}: {app.exception}"


def test_device_savings_slider_can_be_adjusted_with_buttons():
    app = AppTest.from_file(str(ROOT / "dashboard" / "app.py"), default_timeout=90)
    app.run()
    app.radio[0].set_value("Thiết bị tiêu thụ").run()
    assert not app.exception, app.exception

    def current_share():
        return next(widget.value for widget in app.slider if widget.key == "device_scenario")

    def click_button(key):
        next(button for button in app.button if button.key == key).click().run()
        assert not app.exception, app.exception

    assert current_share() == 10
    click_button("device_more")
    assert current_share() == 15
    click_button("device_more")
    assert current_share() == 20
    click_button("device_less")
    assert current_share() == 15
    next(widget for widget in app.slider if widget.key == "device_scenario").set_value(25).run()
    assert current_share() == 25
