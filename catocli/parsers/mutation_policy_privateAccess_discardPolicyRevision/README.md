
## CATO-CLI - mutation.policy.privateAccess.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.privateAccess.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.privateAccess.discardPolicyRevision:

```bash
catocli mutation policy privateAccess discardPolicyRevision -h

catocli mutation policy privateAccess discardPolicyRevision <json>

catocli mutation policy privateAccess discardPolicyRevision --json-file mutation.policy.privateAccess.discardPolicyRevision.json

catocli mutation policy privateAccess discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"privateAccessPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy privateAccess discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "privateAccessPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.privateAccess.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) The input that supplies the requested policy change or query options.
`privateAccessPolicyMutationInput` [PrivateAccessPolicyMutationInput] - (required) Parameters for this policy operation.
