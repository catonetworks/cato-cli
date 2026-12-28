
## CATO-CLI - mutation.policy.dynamicIpAllocation.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.updatePolicy:

```bash
catocli mutation policy dynamicIpAllocation updatePolicy -h

catocli mutation policy dynamicIpAllocation updatePolicy <json>

catocli mutation policy dynamicIpAllocation updatePolicy --json-file mutation.policy.dynamicIpAllocation.updatePolicy.json

catocli mutation policy dynamicIpAllocation updatePolicy '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"dynamicIpAllocationPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy dynamicIpAllocation updatePolicy '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "dynamicIpAllocationPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`dynamicIpAllocationPolicyUpdateInput` [DynamicIpAllocationPolicyUpdateInput] - (required) The input that supplies the requested policy change or query options.
