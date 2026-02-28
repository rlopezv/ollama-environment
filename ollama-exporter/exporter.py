import time
import requests
from prometheus_client import start_http_server, Gauge

g = Gauge("ollama_up", "Ollama status")

while True:
    try:
        r = requests.get("http://ollama:11434")
        g.set(1 if r.status_code == 200 else 0)
    except:
        g.set(0)
    time.sleep(5)
