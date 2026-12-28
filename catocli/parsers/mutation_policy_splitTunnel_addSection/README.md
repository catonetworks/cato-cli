
## CATO-CLI - mutation.policy.splitTunnel.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.addSection) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.addSection:

```bash
catocli mutation policy splitTunnel addSection -h

catocli mutation policy splitTunnel addSection <json>

catocli mutation policy splitTunnel addSection --json-file mutation.policy.splitTunnel.addSection.json

catocli mutation policy splitTunnel addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
        "section": {
            "name": "string"
        }
    },
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
