
## CATO-CLI - mutation.policy.wanNetwork.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.moveSection) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.moveSection:

```bash
catocli mutation policy wanNetwork moveSection -h

catocli mutation policy wanNetwork moveSection <json>

catocli mutation policy wanNetwork moveSection --json-file mutation.policy.wanNetwork.moveSection.json

catocli mutation policy wanNetwork moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
