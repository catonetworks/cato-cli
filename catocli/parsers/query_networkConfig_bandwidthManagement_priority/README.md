
## CATO-CLI - query.networkConfig.bandwidthManagement.priority:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.bandwidthManagement.priority) for documentation on this operation.

### Usage for query.networkConfig.bandwidthManagement.priority:

```bash
catocli query networkConfig bandwidthManagement priority -h

catocli query networkConfig bandwidthManagement priority <json>

catocli query networkConfig bandwidthManagement priority --json-file query.networkConfig.bandwidthManagement.priority.json

catocli query networkConfig bandwidthManagement priority '{"bandwidthManagementRefInput":{"by":"ID","input":"string"}}'

catocli query networkConfig bandwidthManagement priority '{
    "bandwidthManagementRefInput": {
        "by": "ID",
        "input": "string"
    }
}'
```

#### Operation Arguments for query.networkConfig.bandwidthManagement.priority ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`bandwidthManagementRefInput` [BandwidthManagementRefInput] - (required) N/A
