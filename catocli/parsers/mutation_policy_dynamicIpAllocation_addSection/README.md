
## CATO-CLI - mutation.policy.dynamicIpAllocation.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.addSection) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.addSection:

```bash
catocli mutation policy dynamicIpAllocation addSection -h

catocli mutation policy dynamicIpAllocation addSection <json>

catocli mutation policy dynamicIpAllocation addSection --json-file mutation.policy.dynamicIpAllocation.addSection.json

catocli mutation policy dynamicIpAllocation addSection '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}}}'

catocli mutation policy dynamicIpAllocation addSection '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) The input that supplies the requested policy change or query options.
