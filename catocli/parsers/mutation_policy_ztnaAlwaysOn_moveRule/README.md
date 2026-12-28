
## CATO-CLI - mutation.policy.ztnaAlwaysOn.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.moveRule) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.moveRule:

```bash
catocli mutation policy ztnaAlwaysOn moveRule -h

catocli mutation policy ztnaAlwaysOn moveRule <json>

catocli mutation policy ztnaAlwaysOn moveRule --json-file mutation.policy.ztnaAlwaysOn.moveRule.json

catocli mutation policy ztnaAlwaysOn moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
