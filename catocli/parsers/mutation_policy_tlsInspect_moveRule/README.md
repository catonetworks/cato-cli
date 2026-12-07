
## CATO-CLI - mutation.policy.tlsInspect.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.moveRule) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.moveRule:

```bash
catocli mutation policy tlsInspect moveRule -h

catocli mutation policy tlsInspect moveRule <json>

catocli mutation policy tlsInspect moveRule --json-file mutation.policy.tlsInspect.moveRule.json

catocli mutation policy tlsInspect moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Identifies the rule and its destination in the policy ordering.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
