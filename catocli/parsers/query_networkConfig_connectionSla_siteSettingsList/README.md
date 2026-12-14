
## CATO-CLI - query.networkConfig.connectionSla.siteSettingsList:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.connectionSla.siteSettingsList) for documentation on this operation.

### Usage for query.networkConfig.connectionSla.siteSettingsList:

```bash
catocli query networkConfig connectionSla siteSettingsList -h

catocli query networkConfig connectionSla siteSettingsList <json>

catocli query networkConfig connectionSla siteSettingsList --json-file query.networkConfig.connectionSla.siteSettingsList.json

catocli query networkConfig connectionSla siteSettingsList '{"networkConfigConnectionSlaSiteSettingsListInput":{"filter":{"site":{"eq":{"by":"ID","input":"string"},"in":[{"by":"ID","input":"string"}],"neq":{"by":"ID","input":"string"},"nin":[{"by":"ID","input":"string"}]}},"paging":{"from":1,"limit":1},"sort":{"site":{"direction":"ASC","priority":1}}}}'

catocli query networkConfig connectionSla siteSettingsList '{
    "networkConfigConnectionSlaSiteSettingsListInput": {
        "filter": {
            "site": {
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
            "site": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.connectionSla.siteSettingsList ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigConnectionSlaSiteSettingsListInput` [NetworkConfigConnectionSlaSiteSettingsListInput] - (required) N/A
