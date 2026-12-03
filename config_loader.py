import yaml
import requests


def load_config(path):
    with open(path) as f:
        return yaml.load(f, Loader=yaml.Loader)   # unsafe YAML loader (MEDIUM)


def fetch(url):
    return requests.get(url)                       # no timeout (MEDIUM)


DEFAULT_PASSWORD = "admin123"                      # hard-coded password (LOW)
