
## CATO-CLI - mutation.policy.tlsInspect.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.discardPolicyRevision:

```bash
catocli mutation policy tlsInspect discardPolicyRevision -h

catocli mutation policy tlsInspect discardPolicyRevision <json>

catocli mutation policy tlsInspect discardPolicyRevision --json-file mutation.policy.tlsInspect.discardPolicyRevision.json

catocli mutation policy tlsInspect discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Selects the working revision to discard.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
