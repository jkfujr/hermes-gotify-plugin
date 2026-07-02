# hermes-gotify-plugin

[Hermes Agent](https://github.com/NousResearch/hermes-agent) plugin for [Gotify](https://gotify.net) push notifications.

## Features

| Tool | Description | Auth |
|------|-------------|------|
| `gotify_send` | Send push notification (title + message + priority) | appToken |
| `gotify_get_messages` | Read messages (filter by app/since/limit) | clientToken |
| `gotify_delete_message` | Delete a single message by ID | clientToken |
| `gotify_delete_all_messages` | Delete all messages (optionally by app) | clientToken |

## X/Twitter companion

When a push-notification workflow also needs X/Twitter monitoring, account reading, or explicitly enabled posting, pair this plugin with [Hermes Tweet](https://github.com/Xquik-dev/hermes-tweet). Keep Gotify delivery in this plugin, then use Hermes Tweet for the X/Twitter context behind alerts.

## Installation

```bash
git clone https://github.com/jkfujr/hermes-gotify-plugin.git ~/.hermes/plugins/gotify
hermes plugins enable gotify
```

## Configuration

Add to `~/.hermes/.env`:

```bash
GOTIFY_URL=http://your-gotify-server:8080
GOTIFY_APP_TOKEN=your_app_token_here
GOTIFY_CLIENT_TOKEN=your_client_token_here
```

- **GOTIFY_URL** — Gotify server base URL (no trailing `/`)
- **GOTIFY_APP_TOKEN** — Application token for sending. Create in Gotify Web UI → Apps
- **GOTIFY_CLIENT_TOKEN** — Client token for reading/deleting. Create in Gotify Web UI → Clients

## Gotify Token Types

- **appToken** — for `POST /message` (sending). Maps to `GOTIFY_APP_TOKEN`
- **clientToken** — for `GET/DELETE /message` (reading/deleting). Maps to `GOTIFY_CLIENT_TOKEN`

## API Mapping

| Tool | Method | Path |
|------|--------|------|
| `gotify_send` | `POST` | `/message` |
| `gotify_get_messages` | `GET` | `/message` or `/application/{id}/message` |
| `gotify_delete_message` | `DELETE` | `/message/{id}` |
| `gotify_delete_all_messages` | `DELETE` | `/message` or `/application/{id}/message` |

## License

MIT
