
## CATO-CLI - mutation.policy.ztnaAlwaysOn.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.updateRule) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.updateRule:

```bash
catocli mutation policy ztnaAlwaysOn updateRule -h

catocli mutation policy ztnaAlwaysOn updateRule <json>

catocli mutation policy ztnaAlwaysOn updateRule --json-file mutation.policy.ztnaAlwaysOn.updateRule.json

catocli mutation policy ztnaAlwaysOn updateRule '{"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}},"ztnaAlwaysOnUpdateRuleInput":{"id":"id","rule":{"action":"ENFORCE","allowFailOpen":true,"allowUserBypass":true,"antiTamperMode":"OFF","bypassDuration":{"time":1,"unit":"MINUTES"},"description":"string","devicePostureProfile":[{"by":"ID","input":"string"}],"enabled":true,"name":"string","platform":["WINDOWS"],"source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]}}}}'

catocli mutation policy ztnaAlwaysOn updateRule '{
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "ztnaAlwaysOnUpdateRuleInput": {
        "id": "id",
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
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
`ztnaAlwaysOnUpdateRuleInput` [ZtnaAlwaysOnUpdateRuleInput] - (required) The input that supplies the requested policy change or query options.
