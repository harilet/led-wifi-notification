# Simple messaging

Send and read short messages on the Pico from any phone, tablet, or computer on
the same WiFi network. The message board is held in RAM, so messages disappear
when the Pico reboots.

## Connection details

| Setting | Value |
| --- | --- |
| Address | `http://192.168.1.56` |
| Token header | `X-API-Token: 4` |

Use the value of `API_TOKEN` from `firmware/secrets.py` (ask the Pico owner if
you do not have the repo). This guide intentionally does not contain the token.
These endpoints are LAN-only and require that header.

## Read messages

```bash
TOKEN="<API_TOKEN>"

curl -s http://192.168.1.56/message \
  -H "X-API-Token: $TOKEN"
```

Response (oldest message first):

```json
{
  "ok": true,
  "count": 2,
  "messages": [
    {"username": "Ada", "message": "Dinner at 7"},
    {"username": "Sam", "message": "On my way"}
  ]
}
```

## Send a message

```bash
TOKEN="<API_TOKEN>"

curl -s -X POST http://192.168.1.56/message \
  -H "X-API-Token: $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"username": "Ada", "message": "Dinner at 7"}'
```

Response (`201 Created`):

```json
{"ok": true, "message": {"username": "Ada", "message": "Dinner at 7"}}
```

## Rules and limits

- `username` and `message` are both required strings.
- `username` is limited to 32 characters; `message` to 200 characters.
- The board keeps the latest 20 messages and drops the oldest when full.
- Messages are not saved to flash; a reboot clears the board.
- Missing or wrong token returns `401 Unauthorized`.
- Missing/empty fields, wrong types, or over-long values return `400 Bad Request`.
- A normal browser address bar cannot send the token header; use `curl`, a script,
  or an HTTP client app.
