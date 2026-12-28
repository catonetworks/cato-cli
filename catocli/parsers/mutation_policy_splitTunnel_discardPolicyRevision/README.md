
## CATO-CLI - mutation.policy.splitTunnel.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.discardPolicyRevision:

```bash
catocli mutation policy splitTunnel discardPolicyRevision -h

catocli mutation policy splitTunnel discardPolicyRevision <json>

catocli mutation policy splitTunnel discardPolicyRevision --json-file mutation.policy.splitTunnel.discardPolicyRevision.json

catocli mutation policy splitTunnel discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
