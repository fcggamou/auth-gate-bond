def test_status():
    from gate.state import status
    assert status() == "closed"
