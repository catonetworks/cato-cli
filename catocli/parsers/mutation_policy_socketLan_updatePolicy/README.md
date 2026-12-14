
## CATO-CLI - mutation.policy.socketLan.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.socketLan.updatePolicy:

```bash
catocli mutation policy socketLan updatePolicy -h

catocli mutation policy socketLan updatePolicy <json>

catocli mutation policy socketLan updatePolicy --json-file mutation.policy.socketLan.updatePolicy.json

catocli mutation policy socketLan updatePolicy '{"socketLanPolicyMutationInput":{"revision":{"id":"id"}},"socketLanPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy socketLan updatePolicy '{
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "socketLanPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
`socketLanPolicyUpdateInput` [SocketLanPolicyUpdateInput] - (required) Parameters for this policy operation.
