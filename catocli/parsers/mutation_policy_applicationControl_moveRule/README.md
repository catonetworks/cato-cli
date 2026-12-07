
## CATO-CLI - mutation.policy.applicationControl.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.moveRule) for documentation on this operation.

### Usage for mutation.policy.applicationControl.moveRule:

```bash
catocli mutation policy applicationControl moveRule -h

catocli mutation policy applicationControl moveRule <json>

catocli mutation policy applicationControl moveRule --json-file mutation.policy.applicationControl.moveRule.json

catocli mutation policy applicationControl moveRule '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy applicationControl moveRule '{
    "applicationControlPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.applicationControl.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Identifies the rule and its destination in the policy ordering.
