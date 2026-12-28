
## CATO-CLI - mutation.policy.splitTunnel.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.publishPolicyRevision:

```bash
catocli mutation policy splitTunnel publishPolicyRevision -h

catocli mutation policy splitTunnel publishPolicyRevision <json>

catocli mutation policy splitTunnel publishPolicyRevision --json-file mutation.policy.splitTunnel.publishPolicyRevision.json

catocli mutation policy splitTunnel publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
