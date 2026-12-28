
## CATO-CLI - mutation.policy.dynamicIpAllocation.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.createPolicyRevision:

```bash
catocli mutation policy dynamicIpAllocation createPolicyRevision -h

catocli mutation policy dynamicIpAllocation createPolicyRevision <json>

catocli mutation policy dynamicIpAllocation createPolicyRevision --json-file mutation.policy.dynamicIpAllocation.createPolicyRevision.json

catocli mutation policy dynamicIpAllocation createPolicyRevision '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy dynamicIpAllocation createPolicyRevision '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) The input that supplies the requested policy change or query options.
