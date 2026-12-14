
## CATO-CLI - mutation.policy.appTenantRestriction.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.removeRule) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.removeRule:

```bash
catocli mutation policy appTenantRestriction removeRule -h

catocli mutation policy appTenantRestriction removeRule <json>

catocli mutation policy appTenantRestriction removeRule --json-file mutation.policy.appTenantRestriction.removeRule.json

catocli mutation policy appTenantRestriction removeRule '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"appTenantRestrictionRemoveRuleInput":{"id":"id"}}'

catocli mutation policy appTenantRestriction removeRule '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "appTenantRestrictionRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`appTenantRestrictionRemoveRuleInput` [AppTenantRestrictionRemoveRuleInput] - (required) Identifies the App Tenant Restriction rule to remove.
