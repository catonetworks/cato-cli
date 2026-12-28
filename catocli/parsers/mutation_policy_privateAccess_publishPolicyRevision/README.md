
## CATO-CLI - mutation.policy.privateAccess.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.privateAccess.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.privateAccess.publishPolicyRevision:

```bash
catocli mutation policy privateAccess publishPolicyRevision -h

catocli mutation policy privateAccess publishPolicyRevision <json>

catocli mutation policy privateAccess publishPolicyRevision --json-file mutation.policy.privateAccess.publishPolicyRevision.json

catocli mutation policy privateAccess publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"privateAccessPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy privateAccess publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "privateAccessPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.privateAccess.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
`privateAccessPolicyMutationInput` [PrivateAccessPolicyMutationInput] - (required) Parameters for this policy operation.
