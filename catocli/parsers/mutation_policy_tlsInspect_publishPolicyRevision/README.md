
## CATO-CLI - mutation.policy.tlsInspect.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.publishPolicyRevision:

```bash
catocli mutation policy tlsInspect publishPolicyRevision -h

catocli mutation policy tlsInspect publishPolicyRevision <json>

catocli mutation policy tlsInspect publishPolicyRevision --json-file mutation.policy.tlsInspect.publishPolicyRevision.json

catocli mutation policy tlsInspect publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Selects the working revision to publish.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
