
## CATO-CLI - mutation.sites.deleteLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sites.deleteLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.sites.deleteLocalPortForwardingRule:

```bash
catocli mutation sites deleteLocalPortForwardingRule -h

catocli mutation sites deleteLocalPortForwardingRule <json>

catocli mutation sites deleteLocalPortForwardingRule --json-file mutation.sites.deleteLocalPortForwardingRule.json

catocli mutation sites deleteLocalPortForwardingRule '{"siteDeleteLocalPortForwardingRuleInput":{"id":["id1","id2"],"site":{"by":"ID","input":"string"}}}'

catocli mutation sites deleteLocalPortForwardingRule '{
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

#### Operation Arguments for mutation.sites.deleteLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteDeleteLocalPortForwardingRuleInput` [SiteDeleteLocalPortForwardingRuleInput] - (required) N/A
