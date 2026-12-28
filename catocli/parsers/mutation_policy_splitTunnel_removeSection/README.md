
## CATO-CLI - mutation.policy.splitTunnel.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.removeSection) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.removeSection:

```bash
catocli mutation policy splitTunnel removeSection -h

catocli mutation policy splitTunnel removeSection <json>

catocli mutation policy splitTunnel removeSection --json-file mutation.policy.splitTunnel.removeSection.json

catocli mutation policy splitTunnel removeSection '{"policyRemoveSectionInput":{"id":"id"},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
