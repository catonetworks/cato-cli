
## CATO-CLI - mutation.policy.socketLan.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.socketLan.createPolicyRevision:

```bash
catocli mutation policy socketLan createPolicyRevision -h

catocli mutation policy socketLan createPolicyRevision <json>

catocli mutation policy socketLan createPolicyRevision --json-file mutation.policy.socketLan.createPolicyRevision.json

catocli mutation policy socketLan createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan createPolicyRevision '{
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
