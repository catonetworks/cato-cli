
## CATO-CLI - mutation.policy.applicationControl.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.applicationControl.publishPolicyRevision:

```bash
catocli mutation policy applicationControl publishPolicyRevision -h

catocli mutation policy applicationControl publishPolicyRevision <json>

catocli mutation policy applicationControl publishPolicyRevision --json-file mutation.policy.applicationControl.publishPolicyRevision.json

catocli mutation policy applicationControl publishPolicyRevision '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyPublishRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy applicationControl publishPolicyRevision '{
    "applicationControlPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.applicationControl.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Selects the working revision to publish.
