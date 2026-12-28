
## CATO-CLI - mutation.networkConfig.bandwidthManagement.updatePriority:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.bandwidthManagement.updatePriority) for documentation on this operation.

### Usage for mutation.networkConfig.bandwidthManagement.updatePriority:

```bash
catocli mutation networkConfig bandwidthManagement updatePriority -h

catocli mutation networkConfig bandwidthManagement updatePriority <json>

catocli mutation networkConfig bandwidthManagement updatePriority --json-file mutation.networkConfig.bandwidthManagement.updatePriority.json

catocli mutation networkConfig bandwidthManagement updatePriority '{"networkConfigBandwidthManagementUpdatePriorityInput":{"priority":[{"download":{"scale":"ABSOLUTE","value":1},"dscpRemarking":1,"dscpRemarkingOuterHeader":true,"limitType":"NO_LIMIT","priority":1,"ref":{"by":"ID","input":"string"},"upload":{"scale":"ABSOLUTE","value":1}}]}}'

catocli mutation networkConfig bandwidthManagement updatePriority '{
    "networkConfigBandwidthManagementUpdatePriorityInput": {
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
                "ref": {
                    "by": "ID",
                    "input": "string"
                },
                "upload": {
                    "scale": "ABSOLUTE",
                    "value": 1
                }
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.bandwidthManagement.updatePriority ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigBandwidthManagementUpdatePriorityInput` [NetworkConfigBandwidthManagementUpdatePriorityInput] - (required) N/A
