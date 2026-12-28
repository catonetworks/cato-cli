
## CATO-CLI - mutation.policy.dynamicIpAllocation.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.removeRule) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.removeRule:

```bash
catocli mutation policy dynamicIpAllocation removeRule -h

catocli mutation policy dynamicIpAllocation removeRule <json>

catocli mutation policy dynamicIpAllocation removeRule --json-file mutation.policy.dynamicIpAllocation.removeRule.json

catocli mutation policy dynamicIpAllocation removeRule '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"dynamicIpAllocationRemoveRuleInput":{"id":"id"}}'

catocli mutation policy dynamicIpAllocation removeRule '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "dynamicIpAllocationRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`dynamicIpAllocationRemoveRuleInput` [DynamicIpAllocationRemoveRuleInput] - (required) The input that supplies the requested policy change or query options.
