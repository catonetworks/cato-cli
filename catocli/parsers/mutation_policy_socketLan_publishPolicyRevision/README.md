
## CATO-CLI - mutation.policy.socketLan.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.socketLan.publishPolicyRevision:

```bash
catocli mutation policy socketLan publishPolicyRevision -h

catocli mutation policy socketLan publishPolicyRevision <json>

catocli mutation policy socketLan publishPolicyRevision --json-file mutation.policy.socketLan.publishPolicyRevision.json

catocli mutation policy socketLan publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan publishPolicyRevision '{
    "policyPublishRevisionInput": {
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

#### Operation Arguments for mutation.policy.socketLan.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
