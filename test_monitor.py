from types import SimpleNamespace

import requests
from prometheus_client import REGISTRY

import monitor

URL = "https://test.example"


def messwert():
    return REGISTRY.get_sample_value("website_erreichbar", {"url": URL})

def test_pruefe_erreichbar(monkeypatch):
    def antwort_200(url, timeout):
        return SimpleNamespace(status_code=200)

    monkeypatch.setattr(requests, "get", antwort_200)
    monitor.pruefe(URL)
    assert messwert() == 1

def test_pruefe_serverfehler(monkeypatch):
    def antwort_500(url, timeout):
        return SimpleNamespace(status_code=500)

    monkeypatch.setattr(requests, "get", antwort_500)
    monitor.pruefe(URL)
    assert messwert() == 0