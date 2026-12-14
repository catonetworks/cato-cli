
## CATO-CLI - mutation.policy.appTenantRestriction.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.removeSection) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.removeSection:

```bash
catocli mutation policy appTenantRestriction removeSection -h

catocli mutation policy appTenantRestriction removeSection <json>

catocli mutation policy appTenantRestriction removeSection --json-file mutation.policy.appTenantRestriction.removeSection.json

catocli mutation policy appTenantRestriction removeSection '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyRemoveSectionInput":{"id":"id"}}'

catocli mutation policy appTenantRestriction removeSection '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyRemoveSectionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Identifies the policy section to remove.
