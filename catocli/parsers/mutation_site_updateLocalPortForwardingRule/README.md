
## CATO-CLI - mutation.site.updateLocalPortForwardingRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.site.updateLocalPortForwardingRule) for documentation on this operation.

### Usage for mutation.site.updateLocalPortForwardingRule:

```bash
catocli mutation site updateLocalPortForwardingRule -h

catocli mutation site updateLocalPortForwardingRule <json>

catocli mutation site updateLocalPortForwardingRule --json-file mutation.site.updateLocalPortForwardingRule.json

catocli mutation site updateLocalPortForwardingRule '{"siteUpdateLocalPortForwardingRuleInput":{"localPortForwardingRule":[{"allowedRemoteSource":[{"ip":"192.0.2.1","ipRange":{"from":"192.0.2.1","to":"192.0.2.1"},"subnet":"192.0.2.0/24"}],"externalPortRange":{"from":443,"to":443},"id":"id","internalIp":"192.0.2.1","internalPortRange":{"from":443,"to":443},"name":"string"}],"site":{"by":"ID","input":"string"}}}'

catocli mutation site updateLocalPortForwardingRule '{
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

#### Operation Arguments for mutation.site.updateLocalPortForwardingRule ####

`accountId` [ID] - (required) N/A
`siteUpdateLocalPortForwardingRuleInput` [SiteUpdateLocalPortForwardingRuleInput] - (required) N/A
