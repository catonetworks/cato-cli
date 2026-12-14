
## CATO-CLI - mutation.socket.setSocketUpgradePause:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.socket.setSocketUpgradePause) for documentation on this operation.

### Usage for mutation.socket.setSocketUpgradePause:

```bash
catocli mutation socket setSocketUpgradePause -h

catocli mutation socket setSocketUpgradePause <json>

catocli mutation socket setSocketUpgradePause --json-file mutation.socket.setSocketUpgradePause.json

catocli mutation socket setSocketUpgradePause '{"socketSetSocketUpgradePauseInput":{"paused":true,"socketIdentifier":["string1","string2"]}}'

catocli mutation socket setSocketUpgradePause '{
    "socketSetSocketUpgradePauseInput": {
        "paused": true,
        "socketIdentifier": [
            "string1",
            "string2"
        ]
    }
}'
```

#### Operation Arguments for mutation.socket.setSocketUpgradePause ####

`accountId` [ID] - (required) ID of the account that owns the sockets.
`socketSetSocketUpgradePauseInput` [SocketSetSocketUpgradePauseInput] - (required) N/A
