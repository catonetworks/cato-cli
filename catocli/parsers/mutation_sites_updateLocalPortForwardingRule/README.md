
## CATO-CLI - mutation.sites.updateLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sites.updateLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.sites.updateLocalPortForwardingRule:

```bash
catocli mutation sites updateLocalPortForwardingRule -h

catocli mutation sites updateLocalPortForwardingRule <json>

catocli mutation sites updateLocalPortForwardingRule --json-file mutation.sites.updateLocalPortForwardingRule.json

catocli mutation sites updateLocalPortForwardingRule '{"siteUpdateLocalPortForwardingRuleInput":{"localPortForwardingRule":[{"allowedRemoteSource":[{"ip":"192.0.2.1","ipRange":{"from":"192.0.2.1","to":"192.0.2.1"},"subnet":"192.0.2.0/24"}],"externalPortRange":{"from":443,"to":443},"id":"id","internalIp":"192.0.2.1","internalPortRange":{"from":443,"to":443},"name":"string"}],"site":{"by":"ID","input":"string"}}}'

catocli mutation sites updateLocalPortForwardingRule '{
    "siteUpdateLocalPortForwardingRuleInput": {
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
                "id": "id",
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

#### Operation Arguments for mutation.sites.updateLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteUpdateLocalPortForwardingRuleInput` [SiteUpdateLocalPortForwardingRuleInput] - (required) N/A
