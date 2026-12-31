"""Developer account of the cloud connection (no NetSdk.dll needed)."""
import pytest

from vigilo_app import cloud


@pytest.fixture(autouse=True)
def no_account():
    cloud.set_cloud_app(None)
    yield
    cloud.set_cloud_app(None)


def test_account_is_cleaned_and_typed():
    assert cloud.make_cloud_app(" id\n", "k e y", "secret ", " 2 ") == {
        "uuid": "id", "key": "key", "secret": "secret", "moved": 2}


def test_all_empty_means_no_account():
    assert cloud.make_cloud_app("", " ", "", "") == {}


@pytest.mark.parametrize("values", [
    ("id", "key", "", "2"),           # incomplete
    ("id", "key", "secret", ""),
    ("id", "key", "secret", "two"),   # not a number
    ("id", "key", "secret", "-1"),
    ("id", "k" * 64, "secret", "2"),  # does not fit the SDK structure
])
def test_bad_account_is_refused(values):
    with pytest.raises(ValueError):
        cloud.make_cloud_app(*values)


def test_error_text_tells_missing_from_refused_account():
    ev = {"code": cloud.NEED_ACCOUNT, "key": "Connection failed"}
    assert "requires a developer account" in cloud.cloud_error_text(ev)
    cloud.set_cloud_app({"uuid": "id", "key": "key", "secret": "secret", "moved": 2})
    assert "refused the developer account" in cloud.cloud_error_text(ev)
