
## CATO-CLI - query.networkConfig.bandwidthManagement.priorityList:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.bandwidthManagement.priorityList) for documentation on this operation.

### Usage for query.networkConfig.bandwidthManagement.priorityList:

```bash
catocli query networkConfig bandwidthManagement priorityList -h

catocli query networkConfig bandwidthManagement priorityList <json>

catocli query networkConfig bandwidthManagement priorityList --json-file query.networkConfig.bandwidthManagement.priorityList.json

catocli query networkConfig bandwidthManagement priorityList '{"networkConfigBandwidthManagementPriorityListInput":{"filter":{"priority":{"between":[1,2],"eq":1,"gt":1,"gte":1,"in":[1,2],"lt":1,"lte":1,"neq":1,"nin":[1,2]}},"paging":{"from":1,"limit":1},"sort":{"priority":{"direction":"ASC","priority":1}}}}'

catocli query networkConfig bandwidthManagement priorityList '{
    "networkConfigBandwidthManagementPriorityListInput": {
        "filter": {
            "priority": {
                "between": [
                    1,
                    2
                ],
                "eq": 1,
                "gt": 1,
                "gte": 1,
                "in": [
                    1,
                    2
                ],
                "lt": 1,
                "lte": 1,
                "neq": 1,
                "nin": [
                    1,
                    2
                ]
            }
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "priority": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.bandwidthManagement.priorityList ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigBandwidthManagementPriorityListInput` [NetworkConfigBandwidthManagementPriorityListInput] - (required) N/A
