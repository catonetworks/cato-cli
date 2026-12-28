
## CATO-CLI - mutation.policy.splitTunnel.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.removeRule) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.removeRule:

```bash
catocli mutation policy splitTunnel removeRule -h

catocli mutation policy splitTunnel removeRule <json>

catocli mutation policy splitTunnel removeRule --json-file mutation.policy.splitTunnel.removeRule.json

catocli mutation policy splitTunnel removeRule '{"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}},"splitTunnelRemoveRuleInput":{"id":"id"}}'

catocli mutation policy splitTunnel removeRule '{
    "splitTunnelPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "splitTunnelRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.splitTunnel.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
`splitTunnelRemoveRuleInput` [SplitTunnelRemoveRuleInput] - (required) The input that supplies the requested policy change or query options.
