
## CATO-CLI - mutation.policy.socketBypass.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.socketBypass.discardPolicyRevision:

```bash
catocli mutation policy socketBypass discardPolicyRevision -h

catocli mutation policy socketBypass discardPolicyRevision <json>

catocli mutation policy socketBypass discardPolicyRevision --json-file mutation.policy.socketBypass.discardPolicyRevision.json

catocli mutation policy socketBypass discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
