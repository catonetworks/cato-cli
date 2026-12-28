
## CATO-CLI - mutation.policy.sdpStaticIpAllocation.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.sdpStaticIpAllocation.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.sdpStaticIpAllocation.publishPolicyRevision:

```bash
catocli mutation policy sdpStaticIpAllocation publishPolicyRevision -h

catocli mutation policy sdpStaticIpAllocation publishPolicyRevision <json>

catocli mutation policy sdpStaticIpAllocation publishPolicyRevision --json-file mutation.policy.sdpStaticIpAllocation.publishPolicyRevision.json

catocli mutation policy sdpStaticIpAllocation publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"sdpStaticIpAllocationPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy sdpStaticIpAllocation publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "sdpStaticIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.sdpStaticIpAllocation.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
`sdpStaticIpAllocationPolicyMutationInput` [SdpStaticIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
