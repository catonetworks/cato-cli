
## CATO-CLI - query.networkConfig.socketWebUi.passwordStatus:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.socketWebUi.passwordStatus) for documentation on this operation.

### Usage for query.networkConfig.socketWebUi.passwordStatus:

```bash
catocli query networkConfig socketWebUi passwordStatus -h

catocli query networkConfig socketWebUi passwordStatus <json>

catocli query networkConfig socketWebUi passwordStatus --json-file query.networkConfig.socketWebUi.passwordStatus.json

catocli query networkConfig socketWebUi passwordStatus '{"networkConfigSocketWebUiPasswordStatusInput":{"socket":{"by":"ID","input":"string"}}}'

catocli query networkConfig socketWebUi passwordStatus '{
    "networkConfigSocketWebUiPasswordStatusInput": {
        "socket": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.socketWebUi.passwordStatus ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigSocketWebUiPasswordStatusInput` [NetworkConfigSocketWebUiPasswordStatusInput] - (required) Socket whose password status is requested.
