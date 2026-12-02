from iterize import retry_call


def func():
    return "ok"


def test_retry_call_on_success():
    assert retry_call(func) == "ok"
