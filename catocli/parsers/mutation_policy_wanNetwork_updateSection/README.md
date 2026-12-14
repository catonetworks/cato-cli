
## CATO-CLI - mutation.policy.wanNetwork.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.updateSection) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.updateSection:

```bash
catocli mutation policy wanNetwork updateSection -h

catocli mutation policy wanNetwork updateSection <json>

catocli mutation policy wanNetwork updateSection --json-file mutation.policy.wanNetwork.updateSection.json

catocli mutation policy wanNetwork updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
