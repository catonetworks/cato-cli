
## CATO-CLI - mutation.policy.dynamicIpAllocation.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.addRule) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.addRule:

```bash
catocli mutation policy dynamicIpAllocation addRule -h

catocli mutation policy dynamicIpAllocation addRule <json>

catocli mutation policy dynamicIpAllocation addRule --json-file mutation.policy.dynamicIpAllocation.addRule.json

catocli mutation policy dynamicIpAllocation addRule '{"dynamicIpAllocationAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"country":[{"by":"ID","input":"string"}],"description":"string","devicePostureProfile":[{"by":"ID","input":"string"}],"enabled":true,"name":"string","platform":["WINDOWS"],"range":{"globalIpRange":{"by":"ID","input":"string"}},"source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]}}},"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy dynamicIpAllocation addRule '{
    "dynamicIpAllocationAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
        "rule": {
            "country": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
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
            "range": {
                "globalIpRange": {
                    "by": "ID",
                    "input": "string"
                }
            },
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
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationAddRuleInput` [DynamicIpAllocationAddRuleInput] - (required) The input that supplies the requested policy change or query options.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
