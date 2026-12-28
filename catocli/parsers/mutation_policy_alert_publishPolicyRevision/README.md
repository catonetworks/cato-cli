
## CATO-CLI - mutation.policy.alert.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.alert.publishPolicyRevision:

```bash
catocli mutation policy alert publishPolicyRevision -h

catocli mutation policy alert publishPolicyRevision <json>

catocli mutation policy alert publishPolicyRevision --json-file mutation.policy.alert.publishPolicyRevision.json

catocli mutation policy alert publishPolicyRevision '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyPublishRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy alert publishPolicyRevision '{
    "alertPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.alert.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Parameters for this policy operation.
