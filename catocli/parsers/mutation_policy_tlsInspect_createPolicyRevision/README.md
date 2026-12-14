
## CATO-CLI - mutation.policy.tlsInspect.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.createPolicyRevision:

```bash
catocli mutation policy tlsInspect createPolicyRevision -h

catocli mutation policy tlsInspect createPolicyRevision <json>

catocli mutation policy tlsInspect createPolicyRevision --json-file mutation.policy.tlsInspect.createPolicyRevision.json

catocli mutation policy tlsInspect createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect createPolicyRevision '{
    "policyCreateRevisionInput": {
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

#### Operation Arguments for mutation.policy.tlsInspect.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Supplies the revision metadata used to create a private working copy.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
