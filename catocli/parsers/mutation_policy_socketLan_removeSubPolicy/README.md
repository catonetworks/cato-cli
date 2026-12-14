
## CATO-CLI - mutation.policy.socketLan.removeSubPolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.removeSubPolicy) for documentation on this operation.

### Usage for mutation.policy.socketLan.removeSubPolicy:

```bash
catocli mutation policy socketLan removeSubPolicy -h

catocli mutation policy socketLan removeSubPolicy <json>

catocli mutation policy socketLan removeSubPolicy --json-file mutation.policy.socketLan.removeSubPolicy.json

catocli mutation policy socketLan removeSubPolicy '{"socketLanPolicyMutationInput":{"revision":{"id":"id"}},"socketLanRemoveSubPolicyInput":{"ref":{"by":"ID","input":"string"}}}'

catocli mutation policy socketLan removeSubPolicy '{
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "socketLanRemoveSubPolicyInput": {
        "ref": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.removeSubPolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
`socketLanRemoveSubPolicyInput` [SocketLanRemoveSubPolicyInput] - (required) Parameters for this policy operation.
