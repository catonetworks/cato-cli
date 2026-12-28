
## CATO-CLI - mutation.site.deleteLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.site.deleteLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.site.deleteLocalPortForwardingRule:

```bash
catocli mutation site deleteLocalPortForwardingRule -h

catocli mutation site deleteLocalPortForwardingRule <json>

catocli mutation site deleteLocalPortForwardingRule --json-file mutation.site.deleteLocalPortForwardingRule.json

catocli mutation site deleteLocalPortForwardingRule '{"siteDeleteLocalPortForwardingRuleInput":{"id":["id1","id2"],"site":{"by":"ID","input":"string"}}}'

catocli mutation site deleteLocalPortForwardingRule '{
    "siteDeleteLocalPortForwardingRuleInput": {
        "id": [
            "id1",
            "id2"
        ],
        "site": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.site.deleteLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteDeleteLocalPortForwardingRuleInput` [SiteDeleteLocalPortForwardingRuleInput] - (required) N/A
