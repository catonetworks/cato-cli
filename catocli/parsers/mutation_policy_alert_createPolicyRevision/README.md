
## CATO-CLI - mutation.policy.alert.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.alert.createPolicyRevision:

```bash
catocli mutation policy alert createPolicyRevision -h

catocli mutation policy alert createPolicyRevision <json>

catocli mutation policy alert createPolicyRevision --json-file mutation.policy.alert.createPolicyRevision.json

catocli mutation policy alert createPolicyRevision '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy alert createPolicyRevision '{
    "alertPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.alert.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Parameters for this policy operation.
