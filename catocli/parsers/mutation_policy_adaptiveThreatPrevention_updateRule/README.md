
## CATO-CLI - mutation.policy.adaptiveThreatPrevention.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.adaptiveThreatPrevention.updateRule) for documentation on this operation.

### Usage for mutation.policy.adaptiveThreatPrevention.updateRule:

```bash
catocli mutation policy adaptiveThreatPrevention updateRule -h

catocli mutation policy adaptiveThreatPrevention updateRule <json>

catocli mutation policy adaptiveThreatPrevention updateRule --json-file mutation.policy.adaptiveThreatPrevention.updateRule.json

catocli mutation policy adaptiveThreatPrevention updateRule '{"adaptiveThreatPreventionPolicyMutationInput":{"revision":{"id":"id"}},"adaptiveThreatPreventionUpdateRuleInput":{"id":"id","rule":{"description":"string","enabled":true,"name":"string","tracking":{"alert":{"enabled":true,"frequency":"HOURLY","mailingList":[{"by":"ID","input":"string"}],"subscriptionGroup":[{"by":"ID","input":"string"}],"webhook":[{"by":"ID","input":"string"}]},"event":{"enabled":true}},"type":"DISCOVERY"}}}'

catocli mutation policy adaptiveThreatPrevention updateRule '{
    "adaptiveThreatPreventionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "adaptiveThreatPreventionUpdateRuleInput": {
        "id": "id",
        "rule": {
            "description": "string",
            "enabled": true,
            "name": "string",
            "tracking": {
                "alert": {
                    "enabled": true,
                    "frequency": "HOURLY",
                    "mailingList": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "subscriptionGroup": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "webhook": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ]
                },
                "event": {
                    "enabled": true
                }
            },
            "type": "DISCOVERY"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.adaptiveThreatPrevention.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`adaptiveThreatPreventionPolicyMutationInput` [AdaptiveThreatPreventionPolicyMutationInput] - (required) N/A
`adaptiveThreatPreventionUpdateRuleInput` [AdaptiveThreatPreventionUpdateRuleInput] - (required) N/A
