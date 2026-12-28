
## CATO-CLI - mutation.networkConfig.bandwidthManagement.removeSiteOverride:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.bandwidthManagement.removeSiteOverride) for documentation on this operation.

### Usage for mutation.networkConfig.bandwidthManagement.removeSiteOverride:

```bash
catocli mutation networkConfig bandwidthManagement removeSiteOverride -h

catocli mutation networkConfig bandwidthManagement removeSiteOverride <json>

catocli mutation networkConfig bandwidthManagement removeSiteOverride --json-file mutation.networkConfig.bandwidthManagement.removeSiteOverride.json

catocli mutation networkConfig bandwidthManagement removeSiteOverride '{"networkConfigBandwidthManagementRemoveSiteOverrideInput":{"overrides":[{"interfaceId":"id","priority":{"by":"ID","input":"string"},"scope":"ALL_WAN","site":{"by":"ID","input":"string"}}]}}'

catocli mutation networkConfig bandwidthManagement removeSiteOverride '{
    "networkConfigBandwidthManagementRemoveSiteOverrideInput": {
        "overrides": [
            {
                "interfaceId": "id",
                "priority": {
                    "by": "ID",
                    "input": "string"
                },
                "scope": "ALL_WAN",
                "site": {
                    "by": "ID",
                    "input": "string"
                }
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.bandwidthManagement.removeSiteOverride ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigBandwidthManagementRemoveSiteOverrideInput` [NetworkConfigBandwidthManagementRemoveSiteOverrideInput] - (required) N/A
