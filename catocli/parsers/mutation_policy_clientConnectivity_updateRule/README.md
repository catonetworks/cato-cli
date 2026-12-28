
## CATO-CLI - mutation.policy.clientConnectivity.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.updateRule) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.updateRule:

```bash
catocli mutation policy clientConnectivity updateRule -h

catocli mutation policy clientConnectivity updateRule <json>

catocli mutation policy clientConnectivity updateRule --json-file mutation.policy.clientConnectivity.updateRule.json

catocli mutation policy clientConnectivity updateRule '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"clientConnectivityUpdateRuleInput":{"id":"id","rule":{"action":"ALLOW","confidenceLevel":"HIGH","connectionOrigin":["ANY"],"country":[{"by":"ID","input":"string"}],"description":"string","device":[{"by":"ID","input":"string"}],"enabled":true,"name":"string","platform":["WINDOWS"],"source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]},"sourceRange":[{"globalIpRange":{"by":"ID","input":"string"}}]}}}'

catocli mutation policy clientConnectivity updateRule '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "clientConnectivityUpdateRuleInput": {
        "id": "id",
        "rule": {
            "action": "ALLOW",
            "confidenceLevel": "HIGH",
            "connectionOrigin": [
                "ANY"
            ],
            "country": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "description": "string",
            "device": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "enabled": true,
            "name": "string",
            "platform": [
                "WINDOWS"
            ],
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
            "sourceRange": [
                {
                    "globalIpRange": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ]
        }
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`clientConnectivityUpdateRuleInput` [ClientConnectivityUpdateRuleInput] - (required) The input that supplies the requested policy change or query options.
