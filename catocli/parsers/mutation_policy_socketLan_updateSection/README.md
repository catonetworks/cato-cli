
## CATO-CLI - mutation.policy.socketLan.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.updateSection) for documentation on this operation.

### Usage for mutation.policy.socketLan.updateSection:

```bash
catocli mutation policy socketLan updateSection -h

catocli mutation policy socketLan updateSection <json>

catocli mutation policy socketLan updateSection --json-file mutation.policy.socketLan.updateSection.json

catocli mutation policy socketLan updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
