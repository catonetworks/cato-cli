
## CATO-CLI - mutation.networkConfig.bandwidthManagement.createPriority:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.bandwidthManagement.createPriority) for documentation on this operation.

### Usage for mutation.networkConfig.bandwidthManagement.createPriority:

```bash
catocli mutation networkConfig bandwidthManagement createPriority -h

catocli mutation networkConfig bandwidthManagement createPriority <json>

catocli mutation networkConfig bandwidthManagement createPriority --json-file mutation.networkConfig.bandwidthManagement.createPriority.json

catocli mutation networkConfig bandwidthManagement createPriority '{"networkConfigBandwidthManagementCreatePriorityInput":{"priority":[{"download":{"scale":"ABSOLUTE","value":1},"dscpRemarking":1,"dscpRemarkingOuterHeader":true,"limitType":"NO_LIMIT","priority":1,"upload":{"scale":"ABSOLUTE","value":1}}]}}'

catocli mutation networkConfig bandwidthManagement createPriority '{
    "networkConfigBandwidthManagementCreatePriorityInput": {
        "priority": [
            {
                "download": {
                    "scale": "ABSOLUTE",
                    "value": 1
                },
                "dscpRemarking": 1,
                "dscpRemarkingOuterHeader": true,
                "limitType": "NO_LIMIT",
                "priority": 1,
                "upload": {
                    "scale": "ABSOLUTE",
                    "value": 1
                }
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.bandwidthManagement.createPriority ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigBandwidthManagementCreatePriorityInput` [NetworkConfigBandwidthManagementCreatePriorityInput] - (required) N/A
