
## CATO-CLI - mutation.policy.dynamicIpAllocation.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.updateRule) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.updateRule:

```bash
catocli mutation policy dynamicIpAllocation updateRule -h

catocli mutation policy dynamicIpAllocation updateRule <json>

catocli mutation policy dynamicIpAllocation updateRule --json-file mutation.policy.dynamicIpAllocation.updateRule.json

catocli mutation policy dynamicIpAllocation updateRule '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"dynamicIpAllocationUpdateRuleInput":{"id":"id","rule":{"country":[{"by":"ID","input":"string"}],"description":"string","devicePostureProfile":[{"by":"ID","input":"string"}],"enabled":true,"name":"string","platform":["WINDOWS"],"range":{"globalIpRange":{"by":"ID","input":"string"}},"source":{"user":[{"by":"ID","input":"string"}],"usersGroup":[{"by":"ID","input":"string"}]}}}}'

catocli mutation policy dynamicIpAllocation updateRule '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "dynamicIpAllocationUpdateRuleInput": {
        "id": "id",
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
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`dynamicIpAllocationUpdateRuleInput` [DynamicIpAllocationUpdateRuleInput] - (required) The input that supplies the requested policy change or query options.
