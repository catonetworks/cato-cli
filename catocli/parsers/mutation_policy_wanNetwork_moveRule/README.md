
## CATO-CLI - mutation.policy.wanNetwork.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.moveRule) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.moveRule:

```bash
catocli mutation policy wanNetwork moveRule -h

catocli mutation policy wanNetwork moveRule <json>

catocli mutation policy wanNetwork moveRule --json-file mutation.policy.wanNetwork.moveRule.json

catocli mutation policy wanNetwork moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
