
## CATO-CLI - mutation.policy.wanNetwork.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.removeSection) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.removeSection:

```bash
catocli mutation policy wanNetwork removeSection -h

catocli mutation policy wanNetwork removeSection <json>

catocli mutation policy wanNetwork removeSection --json-file mutation.policy.wanNetwork.removeSection.json

catocli mutation policy wanNetwork removeSection '{"policyRemoveSectionInput":{"id":"id"},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
