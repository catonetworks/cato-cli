
## CATO-CLI - mutation.policy.dynamicIpAllocation.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.moveRule) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.moveRule:

```bash
catocli mutation policy dynamicIpAllocation moveRule -h

catocli mutation policy dynamicIpAllocation moveRule <json>

catocli mutation policy dynamicIpAllocation moveRule --json-file mutation.policy.dynamicIpAllocation.moveRule.json

catocli mutation policy dynamicIpAllocation moveRule '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy dynamicIpAllocation moveRule '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
