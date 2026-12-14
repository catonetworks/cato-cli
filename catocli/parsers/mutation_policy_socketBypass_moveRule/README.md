
## CATO-CLI - mutation.policy.socketBypass.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.moveRule) for documentation on this operation.

### Usage for mutation.policy.socketBypass.moveRule:

```bash
catocli mutation policy socketBypass moveRule -h

catocli mutation policy socketBypass moveRule <json>

catocli mutation policy socketBypass moveRule --json-file mutation.policy.socketBypass.moveRule.json

catocli mutation policy socketBypass moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
