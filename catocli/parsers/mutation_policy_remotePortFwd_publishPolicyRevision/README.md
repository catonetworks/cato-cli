
## CATO-CLI - mutation.policy.remotePortFwd.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.publishPolicyRevision:

```bash
catocli mutation policy remotePortFwd publishPolicyRevision -h

catocli mutation policy remotePortFwd publishPolicyRevision <json>

catocli mutation policy remotePortFwd publishPolicyRevision --json-file mutation.policy.remotePortFwd.publishPolicyRevision.json

catocli mutation policy remotePortFwd publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd publishPolicyRevision '{
    "policyPublishRevisionInput": {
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

#### Operation Arguments for mutation.policy.remotePortFwd.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Configuration supplied when working with policy publish revision.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
