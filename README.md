# Ollama Observability Stack

## Incluye
- Ollama + WebUI
- Nginx reverse proxy
- Prometheus + Grafana
- GPU metrics (DCGM)
- Ollama exporter

## Requisitos
- Docker + Docker Compose
- NVIDIA GPU (opcional pero recomendado)
- 16GB RAM mínimo (32GB recomendado)

## Uso

```bash
docker compose up -d
```

Accesos:
- WebUI: http://localhost
- Grafana: http://localhost:3001
- Prometheus: http://localhost:9090

## Consumo estimado

| Recurso | Uso |
|--------|----|
| RAM | 8-32 GB |
| GPU VRAM | 4-24 GB |
| CPU | Medio |

## Notas
- Cambia el modelo en `.env`
- GPU mejora rendimiento significativamente
