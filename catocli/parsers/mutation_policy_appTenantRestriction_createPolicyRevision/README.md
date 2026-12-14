
## CATO-CLI - mutation.policy.appTenantRestriction.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.createPolicyRevision:

```bash
catocli mutation policy appTenantRestriction createPolicyRevision -h

catocli mutation policy appTenantRestriction createPolicyRevision <json>

catocli mutation policy appTenantRestriction createPolicyRevision --json-file mutation.policy.appTenantRestriction.createPolicyRevision.json

catocli mutation policy appTenantRestriction createPolicyRevision '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy appTenantRestriction createPolicyRevision '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Supplies the revision metadata used to create a private working copy.
