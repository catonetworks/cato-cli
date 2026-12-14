
## CATO-CLI - mutation.policy.appTenantRestriction.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.updateSection) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.updateSection:

```bash
catocli mutation policy appTenantRestriction updateSection -h

catocli mutation policy appTenantRestriction updateSection <json>

catocli mutation policy appTenantRestriction updateSection --json-file mutation.policy.appTenantRestriction.updateSection.json

catocli mutation policy appTenantRestriction updateSection '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy appTenantRestriction updateSection '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Identifies the policy section and supplies the fields to change.
