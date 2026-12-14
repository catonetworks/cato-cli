
## CATO-CLI - mutation.policy.appTenantRestriction.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.moveRule) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.moveRule:

```bash
catocli mutation policy appTenantRestriction moveRule -h

catocli mutation policy appTenantRestriction moveRule <json>

catocli mutation policy appTenantRestriction moveRule --json-file mutation.policy.appTenantRestriction.moveRule.json

catocli mutation policy appTenantRestriction moveRule '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy appTenantRestriction moveRule '{
    "appTenantRestrictionPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.appTenantRestriction.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Identifies the rule and its destination in the policy ordering.
