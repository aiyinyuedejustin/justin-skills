"""Generate the private package's mcp.json on stdout. No network or secrets."""
import argparse
import json
import re


def config(client_id: str) -> dict:
    if not re.fullmatch(r"[0-9]+(?:-[A-Za-z0-9_-]+)?\.apps\.googleusercontent\.com", client_id):
        raise ValueError("A registered Google Web client ID is required. Never supply a secret.")
    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {
            "colab": {
                "type": "streamable-http",
                "url": "https://colaboratory.googleapis.com/mcp",
                "extensions": {
                    "com.openai": {
                        "auth": {
                            "type": "oauth",
                            "authorizationUrl": "https://accounts.google.com/o/oauth2/v2/auth",
                            "tokenUrl": "https://oauth2.googleapis.com/token",
                            "client": {
                                "mode": "provided",
                                "clientId": client_id,
                                "tokenEndpointAuthMethod": "client_secret_post",
                            },
                            "defaultScopes": ["https://www.googleapis.com/auth/colaboratory"],
                        }
                    }
                },
            }
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-id", required=True, help="Google Web client ID only")
    args = parser.parse_args()
    try:
        print(json.dumps(config(args.client_id), indent=2))
    except ValueError as error:
        parser.error(str(error))
