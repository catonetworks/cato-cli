
## CATO-CLI - query.networkConfig.bandwidthManagement.siteSettingsList:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.bandwidthManagement.siteSettingsList) for documentation on this operation.

### Usage for query.networkConfig.bandwidthManagement.siteSettingsList:

```bash
catocli query networkConfig bandwidthManagement siteSettingsList -h

catocli query networkConfig bandwidthManagement siteSettingsList <json>

catocli query networkConfig bandwidthManagement siteSettingsList --json-file query.networkConfig.bandwidthManagement.siteSettingsList.json

catocli query networkConfig bandwidthManagement siteSettingsList '{"networkConfigBandwidthManagementSiteSettingsListInput":{"filter":{"site":{"eq":{"by":"ID","input":"string"},"in":[{"by":"ID","input":"string"}]}},"paging":{"from":1,"limit":1},"sort":{"siteName":{"direction":"ASC","priority":1}}}}'

catocli query networkConfig bandwidthManagement siteSettingsList '{
    "networkConfigBandwidthManagementSiteSettingsListInput": {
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
                ]
            }
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "siteName": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.bandwidthManagement.siteSettingsList ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigBandwidthManagementSiteSettingsListInput` [NetworkConfigBandwidthManagementSiteSettingsListInput] - (required) N/A
