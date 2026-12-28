
## CATO-CLI - mutation.policy.ztnaAlwaysOn.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.addRule) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.addRule:

```bash
catocli mutation policy ztnaAlwaysOn addRule -h

catocli mutation policy ztnaAlwaysOn addRule <json>

catocli mutation policy ztnaAlwaysOn addRule --json-file mutation.policy.ztnaAlwaysOn.addRule.json

catocli mutation policy ztnaAlwaysOn addRule '{"ztnaAlwaysOnAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"action":"ENFORCE","allowFailOpen":true,"allowUserBypass":true,"antiTamperMode":"OFF","bypassDuration":{"time":1,"unit":"MINUTES"},"description":"string","devicePostureProfile":[{"by":"ID","input":"string"}],"enabled":true,"name":"string","platform":["WINDOWS"],"source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]}}},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn addRule '{
    "ztnaAlwaysOnAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
        "rule": {
            "action": "ENFORCE",
            "allowFailOpen": true,
            "allowUserBypass": true,
            "antiTamperMode": "OFF",
            "bypassDuration": {
                "time": 1,
                "unit": "MINUTES"
            },
            "description": "string",
            "devicePostureProfile": [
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
            }
        }
    },
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`ztnaAlwaysOnAddRuleInput` [ZtnaAlwaysOnAddRuleInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
