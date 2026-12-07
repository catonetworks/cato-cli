
## CATO-CLI - query.networkConfig.socketWebUi.passwordStatusList:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.socketWebUi.passwordStatusList) for documentation on this operation.

### Usage for query.networkConfig.socketWebUi.passwordStatusList:

```bash
catocli query networkConfig socketWebUi passwordStatusList -h

catocli query networkConfig socketWebUi passwordStatusList <json>

catocli query networkConfig socketWebUi passwordStatusList --json-file query.networkConfig.socketWebUi.passwordStatusList.json

catocli query networkConfig socketWebUi passwordStatusList '{"networkConfigSocketWebUiPasswordStatusListInput":{"filter":{"passwordStatus":{"eq":"DEFAULT","in":["DEFAULT"],"neq":"DEFAULT","nin":["DEFAULT"]},"socket":{"eq":{"by":"ID","input":"string"},"in":[{"by":"ID","input":"string"}],"neq":{"by":"ID","input":"string"},"nin":[{"by":"ID","input":"string"}]}},"paging":{"from":1,"limit":1},"sort":{"expiresAt":{"direction":"ASC","priority":1},"lastUpdated":{"direction":"ASC","priority":1},"passwordStatus":{"direction":"ASC","priority":1},"socketId":{"direction":"ASC","priority":1},"socketName":{"direction":"ASC","priority":1}}}}'

catocli query networkConfig socketWebUi passwordStatusList '{
    "networkConfigSocketWebUiPasswordStatusListInput": {
        "filter": {
            "passwordStatus": {
                "eq": "DEFAULT",
                "in": [
                    "DEFAULT"
                ],
                "neq": "DEFAULT",
                "nin": [
                    "DEFAULT"
                ]
            },
            "socket": {
                "eq": {
                    "by": "ID",
                    "input": "string"
                },
                "in": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ],
                "neq": {
                    "by": "ID",
                    "input": "string"
                },
                "nin": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ]
            }
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "expiresAt": {
                "direction": "ASC",
                "priority": 1
            },
            "lastUpdated": {
                "direction": "ASC",
                "priority": 1
            },
            "passwordStatus": {
                "direction": "ASC",
                "priority": 1
            },
            "socketId": {
                "direction": "ASC",
                "priority": 1
            },
            "socketName": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.socketWebUi.passwordStatusList ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigSocketWebUiPasswordStatusListInput` [NetworkConfigSocketWebUiPasswordStatusListInput] - (required) Filters, sorting, and pagination for Socket password statuses.
