
## CATO-CLI - mutation.policy.splitTunnel.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.createPolicyRevision:

```bash
catocli mutation policy splitTunnel createPolicyRevision -h

catocli mutation policy splitTunnel createPolicyRevision <json>

catocli mutation policy splitTunnel createPolicyRevision --json-file mutation.policy.splitTunnel.createPolicyRevision.json

catocli mutation policy splitTunnel createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel createPolicyRevision '{
    "policyCreateRevisionInput": {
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

#### Operation Arguments for mutation.policy.splitTunnel.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Parameters for this policy operation.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
