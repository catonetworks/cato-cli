
## CATO-CLI - query.site.localPortForwardingRuleList:
[Click here](https://api.catonetworks.com/documentation/#query-query.site.localPortForwardingRuleList) for documentation on this operation.

### Usage for query.site.localPortForwardingRuleList:

```bash
catocli query site localPortForwardingRuleList -h

catocli query site localPortForwardingRuleList <json>

catocli query site localPortForwardingRuleList --json-file query.site.localPortForwardingRuleList.json

catocli query site localPortForwardingRuleList '{"siteLocalPortForwardingRuleListInput":{"filter":{"name":{"eq":"string","in":["string1","string2"],"neq":"string","nin":["string1","string2"]},"site":{"by":"ID","input":"string"}},"paging":{"from":1,"limit":1},"sort":{"name":{"direction":"ASC","priority":1}}}}'

catocli query site localPortForwardingRuleList '{
    "siteLocalPortForwardingRuleListInput": {
        "filter": {
            "name": {
                "eq": "string",
                "in": [
                    "string1",
                    "string2"
                ],
                "neq": "string",
                "nin": [
                    "string1",
                    "string2"
                ]
            },
            "site": {
                "by": "ID",
                "input": "string"
            }
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "name": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.site.localPortForwardingRuleList ####

`accountId` [ID] - (required) N/A
`siteLocalPortForwardingRuleListInput` [SiteLocalPortForwardingRuleListInput] - (required) N/A
