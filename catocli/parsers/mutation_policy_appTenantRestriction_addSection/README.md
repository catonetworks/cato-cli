
## CATO-CLI - mutation.policy.appTenantRestriction.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.addSection) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.addSection:

```bash
catocli mutation policy appTenantRestriction addSection -h

catocli mutation policy appTenantRestriction addSection <json>

catocli mutation policy appTenantRestriction addSection --json-file mutation.policy.appTenantRestriction.addSection.json

catocli mutation policy appTenantRestriction addSection '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}}}'

catocli mutation policy appTenantRestriction addSection '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Defines the policy section and its placement.
