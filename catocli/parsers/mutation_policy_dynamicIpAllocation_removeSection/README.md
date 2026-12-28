
## CATO-CLI - mutation.policy.dynamicIpAllocation.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.removeSection) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.removeSection:

```bash
catocli mutation policy dynamicIpAllocation removeSection -h

catocli mutation policy dynamicIpAllocation removeSection <json>

catocli mutation policy dynamicIpAllocation removeSection --json-file mutation.policy.dynamicIpAllocation.removeSection.json

catocli mutation policy dynamicIpAllocation removeSection '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyRemoveSectionInput":{"id":"id"}}'

catocli mutation policy dynamicIpAllocation removeSection '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyRemoveSectionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) The input that supplies the requested policy change or query options.
