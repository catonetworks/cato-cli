
## CATO-CLI - mutation.policy.socketLan.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketLan.moveRule) for documentation on this operation.

### Usage for mutation.policy.socketLan.moveRule:

```bash
catocli mutation policy socketLan moveRule -h

catocli mutation policy socketLan moveRule <json>

catocli mutation policy socketLan moveRule --json-file mutation.policy.socketLan.moveRule.json

catocli mutation policy socketLan moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"socketLanPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketLan moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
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

#### Operation Arguments for mutation.policy.socketLan.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Parameters for this policy operation.
`socketLanPolicyMutationInput` [SocketLanPolicyMutationInput] - (required) Parameters for this policy operation.
