
## CATO-CLI - mutation.policy.alert.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.alert.discardPolicyRevision:

```bash
catocli mutation policy alert discardPolicyRevision -h

catocli mutation policy alert discardPolicyRevision <json>

catocli mutation policy alert discardPolicyRevision --json-file mutation.policy.alert.discardPolicyRevision.json

catocli mutation policy alert discardPolicyRevision '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy alert discardPolicyRevision '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.alert.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Parameters for this policy operation.
