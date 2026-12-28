
## CATO-CLI - mutation.policy.sdpStaticIpAllocation.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.sdpStaticIpAllocation.moveSection) for documentation on this operation.

### Usage for mutation.policy.sdpStaticIpAllocation.moveSection:

```bash
catocli mutation policy sdpStaticIpAllocation moveSection -h

catocli mutation policy sdpStaticIpAllocation moveSection <json>

catocli mutation policy sdpStaticIpAllocation moveSection --json-file mutation.policy.sdpStaticIpAllocation.moveSection.json

catocli mutation policy sdpStaticIpAllocation moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"sdpStaticIpAllocationPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy sdpStaticIpAllocation moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "sdpStaticIpAllocationPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.sdpStaticIpAllocation.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`sdpStaticIpAllocationPolicyMutationInput` [SdpStaticIpAllocationPolicyMutationInput] - (required) Parameters for this policy operation.
