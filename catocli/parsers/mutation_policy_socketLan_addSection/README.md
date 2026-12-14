
## CATO-CLI - mutation.policy.socketLan.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.addSection) for documentation on this operation.

### Usage for mutation.policy.socketLan.addSection:

```bash
catocli mutation policy socketLan addSection -h

catocli mutation policy socketLan addSection <json>

catocli mutation policy socketLan addSection --json-file mutation.policy.socketLan.addSection.json

catocli mutation policy socketLan addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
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

#### Operation Arguments for mutation.policy.socketLan.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
