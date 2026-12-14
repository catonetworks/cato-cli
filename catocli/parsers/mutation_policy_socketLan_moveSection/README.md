
## CATO-CLI - mutation.policy.socketLan.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.moveSection) for documentation on this operation.

### Usage for mutation.policy.socketLan.moveSection:

```bash
catocli mutation policy socketLan moveSection -h

catocli mutation policy socketLan moveSection <json>

catocli mutation policy socketLan moveSection --json-file mutation.policy.socketLan.moveSection.json

catocli mutation policy socketLan moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
