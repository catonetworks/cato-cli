
## CATO-CLI - mutation.policy.remotePortFwd.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.discardPolicyRevision:

```bash
catocli mutation policy remotePortFwd discardPolicyRevision -h

catocli mutation policy remotePortFwd discardPolicyRevision <json>

catocli mutation policy remotePortFwd discardPolicyRevision --json-file mutation.policy.remotePortFwd.discardPolicyRevision.json

catocli mutation policy remotePortFwd discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Configuration supplied when working with policy discard revision.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
