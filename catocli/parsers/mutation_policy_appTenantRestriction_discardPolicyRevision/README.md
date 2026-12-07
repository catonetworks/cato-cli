
## CATO-CLI - mutation.policy.appTenantRestriction.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.appTenantRestriction.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.appTenantRestriction.discardPolicyRevision:

```bash
catocli mutation policy appTenantRestriction discardPolicyRevision -h

catocli mutation policy appTenantRestriction discardPolicyRevision <json>

catocli mutation policy appTenantRestriction discardPolicyRevision --json-file mutation.policy.appTenantRestriction.discardPolicyRevision.json

catocli mutation policy appTenantRestriction discardPolicyRevision '{"appTenantRestrictionPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy appTenantRestriction discardPolicyRevision '{
    "appTenantRestrictionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.appTenantRestriction.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`appTenantRestrictionPolicyMutationInput` [AppTenantRestrictionPolicyMutationInput] - (required) Parameters for this policy operation.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Selects the working revision to discard.
