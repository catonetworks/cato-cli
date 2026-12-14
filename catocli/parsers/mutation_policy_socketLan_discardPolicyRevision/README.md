
## CATO-CLI - mutation.policy.socketLan.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.socketLan.discardPolicyRevision:

```bash
catocli mutation policy socketLan discardPolicyRevision -h

catocli mutation policy socketLan discardPolicyRevision <json>

catocli mutation policy socketLan discardPolicyRevision --json-file mutation.policy.socketLan.discardPolicyRevision.json

catocli mutation policy socketLan discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
