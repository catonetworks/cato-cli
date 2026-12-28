
## CATO-CLI - mutation.policy.splitTunnel.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.splitTunnel.moveRule) for documentation on this operation.

### Usage for mutation.policy.splitTunnel.moveRule:

```bash
catocli mutation policy splitTunnel moveRule -h

catocli mutation policy splitTunnel moveRule <json>

catocli mutation policy splitTunnel moveRule --json-file mutation.policy.splitTunnel.moveRule.json

catocli mutation policy splitTunnel moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"splitTunnelPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy splitTunnel moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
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

#### Operation Arguments for mutation.policy.splitTunnel.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
`splitTunnelPolicyMutationInput` [SplitTunnelPolicyMutationInput] - (required) Parameters for this policy operation.
