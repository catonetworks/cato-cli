
## CATO-CLI - mutation.policy.appTenantRestriction.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.moveSection) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.moveSection:

```bash
catocli mutation policy appTenantRestriction moveSection -h

catocli mutation policy appTenantRestriction moveSection <json>

catocli mutation policy appTenantRestriction moveSection --json-file mutation.policy.appTenantRestriction.moveSection.json

catocli mutation policy appTenantRestriction moveSection '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}}}'

catocli mutation policy appTenantRestriction moveSection '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Identifies the section and its destination in the policy ordering.
