
## CATO-CLI - mutation.policy.privateAccess.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.privateAccess.moveRule) for documentation on this operation.

### Usage for mutation.policy.privateAccess.moveRule:

```bash
catocli mutation policy privateAccess moveRule -h

catocli mutation policy privateAccess moveRule <json>

catocli mutation policy privateAccess moveRule --json-file mutation.policy.privateAccess.moveRule.json

catocli mutation policy privateAccess moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"privateAccessPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy privateAccess moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "privateAccessPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.privateAccess.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
`privateAccessPolicyMutationInput` [PrivateAccessPolicyMutationInput] - (required) Parameters for this policy operation.
