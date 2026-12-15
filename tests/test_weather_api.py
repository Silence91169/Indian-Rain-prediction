import requests

from utils.weather_api import get_current_weather


class FakeResponse:
    def __init__(self, payload, status=200):
        self._payload = payload
        self.status_code = status

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}")


class FakeSession:
    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []

    def get(self, url, params=None, timeout=None):
        self.calls.append((url, params, timeout))
        result = self.responses.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


GEO_OK = FakeResponse({"results": [{"name": "Mumbai", "latitude": 19.07, "longitude": 72.88}]})
WEATHER_OK = FakeResponse({"current": {"temperature_2m": 29.5, "relative_humidity_2m": 81}})


def test_returns_weather_for_known_city():
    session = FakeSession(GEO_OK, WEATHER_OK)
    data, error = get_current_weather("Mumbai", session=session)
    assert error is None
    assert data == {"city": "Mumbai", "temperature": 29.5, "humidity": 81}


def test_every_request_has_timeout_and_encoded_params():
    session = FakeSession(GEO_OK, WEATHER_OK)
    get_current_weather("New Delhi&count=99", session=session)
    for _url, params, timeout in session.calls:
        assert timeout is not None
        assert isinstance(params, dict)
    assert session.calls[0][1]["name"] == "New Delhi&count=99"


def test_unknown_city():
    data, error = get_current_weather("Atlantis", session=FakeSession(FakeResponse({})))
    assert data is None and error == "City not found."


def test_blank_and_oversized_input_rejected_without_network():
    session = FakeSession()
    assert get_current_weather("   ", session=session)[0] is None
    assert get_current_weather("x" * 101, session=session)[0] is None
    assert session.calls == []


def test_network_failure_is_reported_not_raised():
    data, error = get_current_weather("Pune", session=FakeSession(requests.ConnectionError()))
    assert data is None and "unavailable" in error


def test_http_error_is_reported():
    data, error = get_current_weather("Pune", session=FakeSession(FakeResponse({}, status=503)))
    assert data is None and "unavailable" in error


def test_incomplete_weather_payload():
    session = FakeSession(GEO_OK, FakeResponse({"current": {"temperature_2m": 30}}))
    data, error = get_current_weather("Mumbai", session=session)
    assert data is None and "incomplete" in error
