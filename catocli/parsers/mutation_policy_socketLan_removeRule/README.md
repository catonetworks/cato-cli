
## CATO-CLI - mutation.policy.socketLan.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.removeRule) for documentation on this operation.

### Usage for mutation.policy.socketLan.removeRule:

```bash
catocli mutation policy socketLan removeRule -h

catocli mutation policy socketLan removeRule <json>

catocli mutation policy socketLan removeRule --json-file mutation.policy.socketLan.removeRule.json

catocli mutation policy socketLan removeRule '{"socketLanPolicyMutationInput":{"revision":{"id":"id"}},"socketLanRemoveRuleInput":{"id":"id"}}'

catocli mutation policy socketLan removeRule '{
    "socketLanPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "socketLanRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.socketLan.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
`socketLanRemoveRuleInput` [SocketLanRemoveRuleInput] - (required) Parameters for this policy operation.
