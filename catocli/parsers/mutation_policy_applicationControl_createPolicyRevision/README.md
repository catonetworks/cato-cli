
## CATO-CLI - mutation.policy.applicationControl.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.applicationControl.createPolicyRevision:

```bash
catocli mutation policy applicationControl createPolicyRevision -h

catocli mutation policy applicationControl createPolicyRevision <json>

catocli mutation policy applicationControl createPolicyRevision --json-file mutation.policy.applicationControl.createPolicyRevision.json

catocli mutation policy applicationControl createPolicyRevision '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy applicationControl createPolicyRevision '{
    "applicationControlPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.applicationControl.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Supplies the revision metadata used to create a private working copy.
