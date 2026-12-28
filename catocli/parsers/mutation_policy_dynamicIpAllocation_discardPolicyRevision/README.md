
## CATO-CLI - mutation.policy.dynamicIpAllocation.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.discardPolicyRevision:

```bash
catocli mutation policy dynamicIpAllocation discardPolicyRevision -h

catocli mutation policy dynamicIpAllocation discardPolicyRevision <json>

catocli mutation policy dynamicIpAllocation discardPolicyRevision --json-file mutation.policy.dynamicIpAllocation.discardPolicyRevision.json

catocli mutation policy dynamicIpAllocation discardPolicyRevision '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy dynamicIpAllocation discardPolicyRevision '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) The input that supplies the requested policy change or query options.
