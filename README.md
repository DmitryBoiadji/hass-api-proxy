# Home Assistant API Proxy

A lightweight proxy service that exposes Home Assistant API for a limited set of entities. Useful for sharing specific sensor data without exposing your full Home Assistant instance.

## Quick Start

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Configure `.env`:
```env
HASS_URL=http://homeassistant.local:8123
HASS_TOKEN=your_long_lived_access_token
ALLOWED_ENTITIES=sensor.living_room_*,light.kitchen_*,switch.bedroom_main
HASS_VERIFY_SSL=true
```

Set `HASS_VERIFY_SSL=false` if using HTTPS with a self-signed certificate.

Wildcards supported:
- `*` matches any characters (e.g., `sensor.temperature_*` matches `sensor.temperature_living_room`)
- `?` matches a single character (e.g., `light.lamp_?` matches `light.lamp_1`, `light.lamp_2`)

To create a token in Home Assistant: Profile → Long-Lived Access Tokens → Create Token

3. Run with Docker:
```bash
docker compose up -d
```

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Service status and list of allowed entities |
| `GET /api/states` | States of all allowed entities |
| `GET /api/states/{entity_id}` | State of a specific entity |

## Example Response

```json
{
  "entity_id": "sensor.temperature",
  "state": "22.5",
  "attributes": {
    "unit_of_measurement": "°C",
    "friendly_name": "Living Room Temperature"
  },
  "last_changed": "2024-01-15T10:30:00+00:00",
  "last_updated": "2024-01-15T10:30:00+00:00"
}
```

## Local Development

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8122
```
