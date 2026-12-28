from app.analyze import summarize


def test_informational():
    result = summarize(["GET /home 100"])
    assert result == {"requests": 1, "1xx": 1}


def test_success_request():
    result = summarize(["GET /home 200"])
    assert result == {"requests": 1, "2xx": 1}


def test_redirection():
    result = summarize(["GET /home 301"])
    assert result == {"requests": 1, "3xx": 1}


def test_client_error():
    result = summarize(["GET /profile 404"])
    assert result == {"requests": 1, "4xx": 1}


def test_server_error():
    result = summarize(["GET /api 500"])
    assert result == {"requests": 1, "5xx": 1}


def test_invalid_log():
    result = summarize(["broken line"])
    assert result == {"invalid": 1}


def test_invalid_status():
    result = summarize(["GET /home 999"])
    assert result == {"invalid": 1}


def test_empty_log():
    result = summarize([])
    assert result == {}