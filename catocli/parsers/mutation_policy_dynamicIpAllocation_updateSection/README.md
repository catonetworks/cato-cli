
## CATO-CLI - mutation.policy.dynamicIpAllocation.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.updateSection) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.updateSection:

```bash
catocli mutation policy dynamicIpAllocation updateSection -h

catocli mutation policy dynamicIpAllocation updateSection <json>

catocli mutation policy dynamicIpAllocation updateSection --json-file mutation.policy.dynamicIpAllocation.updateSection.json

catocli mutation policy dynamicIpAllocation updateSection '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy dynamicIpAllocation updateSection '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) The input that supplies the requested policy change or query options.
