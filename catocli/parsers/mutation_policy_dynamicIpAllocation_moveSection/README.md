
## CATO-CLI - mutation.policy.dynamicIpAllocation.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.moveSection) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.moveSection:

```bash
catocli mutation policy dynamicIpAllocation moveSection -h

catocli mutation policy dynamicIpAllocation moveSection <json>

catocli mutation policy dynamicIpAllocation moveSection --json-file mutation.policy.dynamicIpAllocation.moveSection.json

catocli mutation policy dynamicIpAllocation moveSection '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}}}'

catocli mutation policy dynamicIpAllocation moveSection '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) The input that supplies the requested policy change or query options.
