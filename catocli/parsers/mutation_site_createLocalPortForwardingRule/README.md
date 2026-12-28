
## CATO-CLI - mutation.site.createLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.site.createLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.site.createLocalPortForwardingRule:

```bash
catocli mutation site createLocalPortForwardingRule -h

catocli mutation site createLocalPortForwardingRule <json>

catocli mutation site createLocalPortForwardingRule --json-file mutation.site.createLocalPortForwardingRule.json

catocli mutation site createLocalPortForwardingRule '{"siteCreateLocalPortForwardingRuleInput":{"localPortForwardingRule":[{"allowedRemoteSource":[{"ip":"192.0.2.1","ipRange":{"from":"192.0.2.1","to":"192.0.2.1"},"subnet":"192.0.2.0/24"}],"externalPortRange":{"from":443,"to":443},"internalIp":"192.0.2.1","internalPortRange":{"from":443,"to":443},"name":"string"}],"site":{"by":"ID","input":"string"}}}'

catocli mutation site createLocalPortForwardingRule '{
    "siteCreateLocalPortForwardingRuleInput": {
        "localPortForwardingRule": [
            {
                "allowedRemoteSource": [
                    {
                        "ip": "192.0.2.1",
                        "ipRange": {
                            "from": "192.0.2.1",
                            "to": "192.0.2.1"
                        },
                        "subnet": "192.0.2.0/24"
                    }
                ],
                "externalPortRange": {
                    "from": 443,
                    "to": 443
                },
                "internalIp": "192.0.2.1",
                "internalPortRange": {
                    "from": 443,
                    "to": 443
                },
                "name": "string"
            }
        ],
        "site": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.site.createLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteCreateLocalPortForwardingRuleInput` [SiteCreateLocalPortForwardingRuleInput] - (required) N/A
