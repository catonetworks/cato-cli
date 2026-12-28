
## CATO-CLI - mutation.networkConfig.bandwidthManagement.deletePriority:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.bandwidthManagement.deletePriority) for documentation on this operation.

### Usage for mutation.networkConfig.bandwidthManagement.deletePriority:

```bash
catocli mutation networkConfig bandwidthManagement deletePriority -h

catocli mutation networkConfig bandwidthManagement deletePriority <json>

catocli mutation networkConfig bandwidthManagement deletePriority --json-file mutation.networkConfig.bandwidthManagement.deletePriority.json

catocli mutation networkConfig bandwidthManagement deletePriority '{"networkConfigBandwidthManagementDeletePriorityInput":{"priority":[{"by":"ID","input":"string"}]}}'

catocli mutation networkConfig bandwidthManagement deletePriority '{
    "networkConfigBandwidthManagementDeletePriorityInput": {
        "priority": [
            {
                "by": "ID",
                "input": "string"
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.bandwidthManagement.deletePriority ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigBandwidthManagementDeletePriorityInput` [NetworkConfigBandwidthManagementDeletePriorityInput] - (required) N/A
