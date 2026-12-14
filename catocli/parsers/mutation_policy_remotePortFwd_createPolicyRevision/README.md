
## CATO-CLI - mutation.policy.remotePortFwd.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.createPolicyRevision:

```bash
catocli mutation policy remotePortFwd createPolicyRevision -h

catocli mutation policy remotePortFwd createPolicyRevision <json>

catocli mutation policy remotePortFwd createPolicyRevision --json-file mutation.policy.remotePortFwd.createPolicyRevision.json

catocli mutation policy remotePortFwd createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd createPolicyRevision '{
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Configuration supplied when working with policy create revision.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
