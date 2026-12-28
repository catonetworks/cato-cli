
## CATO-CLI - mutation.policy.splitTunnel.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.moveSection) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.moveSection:

```bash
catocli mutation policy splitTunnel moveSection -h

catocli mutation policy splitTunnel moveSection <json>

catocli mutation policy splitTunnel moveSection --json-file mutation.policy.splitTunnel.moveSection.json

catocli mutation policy splitTunnel moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
