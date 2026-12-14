
## CATO-CLI - mutation.policy.socketLan.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.removeSection) for documentation on this operation.

### Usage for mutation.policy.socketLan.removeSection:

```bash
catocli mutation policy socketLan removeSection -h

catocli mutation policy socketLan removeSection <json>

catocli mutation policy socketLan removeSection --json-file mutation.policy.socketLan.removeSection.json

catocli mutation policy socketLan removeSection '{"policyRemoveSectionInput":{"id":"id"},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
