
## CATO-CLI - mutation.policy.alert.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.moveRule) for documentation on this operation.

### Usage for mutation.policy.alert.moveRule:

```bash
catocli mutation policy alert moveRule -h

catocli mutation policy alert moveRule <json>

catocli mutation policy alert moveRule --json-file mutation.policy.alert.moveRule.json

catocli mutation policy alert moveRule '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy alert moveRule '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.alert.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Parameters for this policy operation.
