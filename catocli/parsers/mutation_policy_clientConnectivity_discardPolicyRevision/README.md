
## CATO-CLI - mutation.policy.clientConnectivity.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.discardPolicyRevision:

```bash
catocli mutation policy clientConnectivity discardPolicyRevision -h

catocli mutation policy clientConnectivity discardPolicyRevision <json>

catocli mutation policy clientConnectivity discardPolicyRevision --json-file mutation.policy.clientConnectivity.discardPolicyRevision.json

catocli mutation policy clientConnectivity discardPolicyRevision '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy clientConnectivity discardPolicyRevision '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) The input that supplies the requested policy change or query options.
