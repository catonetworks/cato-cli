
## CATO-CLI - mutation.policy.dynamicIpAllocation.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.dynamicIpAllocation.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.dynamicIpAllocation.publishPolicyRevision:

```bash
catocli mutation policy dynamicIpAllocation publishPolicyRevision -h

catocli mutation policy dynamicIpAllocation publishPolicyRevision <json>

catocli mutation policy dynamicIpAllocation publishPolicyRevision --json-file mutation.policy.dynamicIpAllocation.publishPolicyRevision.json

catocli mutation policy dynamicIpAllocation publishPolicyRevision '{"dynamicIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"policyPublishRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy dynamicIpAllocation publishPolicyRevision '{
    "dynamicIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.dynamicIpAllocation.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`dynamicIpAllocationPolicyMutationInput` [DynamicIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
