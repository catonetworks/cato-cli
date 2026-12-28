
## CATO-CLI - mutation.policy.splitTunnel.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.addRule) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.addRule:

```bash
catocli mutation policy splitTunnel addRule -h

catocli mutation policy splitTunnel addRule <json>

catocli mutation policy splitTunnel addRule --json-file mutation.policy.splitTunnel.addRule.json

catocli mutation policy splitTunnel addRule '{"splitTunnelAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"action":"EXCLUDE","country":[{"by":"ID","input":"string"}],"coverage":"ALL","description":"string","destination":{"application":[{"by":"ID","input":"string"}],"domain":["example.com"],"fqdn":["host.example.com"],"globalIpRange":[{"by":"ID","input":"string"}]},"dnsExclusion":{"domain":["example.com"]},"enabled":true,"name":"string","platform":["WINDOWS"],"routingPriority":"LAN","source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]},"sourceNetwork":{"sourceNetworkType":"ANY"}}},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel addRule '{
    "splitTunnelAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
        "rule": {
            "action": "EXCLUDE",
            "country": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "coverage": "ALL",
            "description": "string",
            "destination": {
                "application": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ],
                "domain": [
                    "example.com"
                ],
                "fqdn": [
                    "host.example.com"
                ],
                "globalIpRange": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ]
            },
            "dnsExclusion": {
                "domain": [
                    "example.com"
                ]
            },
            "enabled": true,
            "name": "string",
            "platform": [
                "WINDOWS"
            ],
            "routingPriority": "LAN",
            "source": {
                "user": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ],
                "usersGroup": [
                    {
                        "by": "ID",
                        "input": "string"
                    }
                ]
            },
            "sourceNetwork": {
                "sourceNetworkType": "ANY"
            }
        }
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`splitTunnelAddRuleInput` [SplitTunnelAddRuleInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
