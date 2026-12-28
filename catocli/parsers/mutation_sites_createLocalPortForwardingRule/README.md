
## CATO-CLI - mutation.sites.createLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sites.createLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.sites.createLocalPortForwardingRule:

```bash
catocli mutation sites createLocalPortForwardingRule -h

catocli mutation sites createLocalPortForwardingRule <json>

catocli mutation sites createLocalPortForwardingRule --json-file mutation.sites.createLocalPortForwardingRule.json

catocli mutation sites createLocalPortForwardingRule '{"siteCreateLocalPortForwardingRuleInput":{"localPortForwardingRule":[{"allowedRemoteSource":[{"ip":"192.0.2.1","ipRange":{"from":"192.0.2.1","to":"192.0.2.1"},"subnet":"192.0.2.0/24"}],"externalPortRange":{"from":443,"to":443},"internalIp":"192.0.2.1","internalPortRange":{"from":443,"to":443},"name":"string"}],"site":{"by":"ID","input":"string"}}}'

catocli mutation sites createLocalPortForwardingRule '{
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

#### Operation Arguments for mutation.sites.createLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteCreateLocalPortForwardingRuleInput` [SiteCreateLocalPortForwardingRuleInput] - (required) N/A
