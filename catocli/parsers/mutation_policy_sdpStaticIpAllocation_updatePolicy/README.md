
## CATO-CLI - mutation.policy.sdpStaticIpAllocation.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.sdpStaticIpAllocation.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.sdpStaticIpAllocation.updatePolicy:

```bash
catocli mutation policy sdpStaticIpAllocation updatePolicy -h

catocli mutation policy sdpStaticIpAllocation updatePolicy <json>

catocli mutation policy sdpStaticIpAllocation updatePolicy --json-file mutation.policy.sdpStaticIpAllocation.updatePolicy.json

catocli mutation policy sdpStaticIpAllocation updatePolicy '{"sdpStaticIpAllocationPolicyMutationInput":{"revision":{"id":"id"}},"sdpStaticIpAllocationPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy sdpStaticIpAllocation updatePolicy '{
    "sdpStaticIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "sdpStaticIpAllocationPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.sdpStaticIpAllocation.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`sdpStaticIpAllocationPolicyMutationInput` [SdpStaticIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
`sdpStaticIpAllocationPolicyUpdateInput` [SdpStaticIpAllocationPolicyUpdateInput] - (required) The input that supplies the requested policy change or query options.
