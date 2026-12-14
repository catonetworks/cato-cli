
## CATO-CLI - mutation.policy.wanNetwork.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.removeRule) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.removeRule:

```bash
catocli mutation policy wanNetwork removeRule -h

catocli mutation policy wanNetwork removeRule <json>

catocli mutation policy wanNetwork removeRule --json-file mutation.policy.wanNetwork.removeRule.json

catocli mutation policy wanNetwork removeRule '{"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}},"wanNetworkRemoveRuleInput":{"id":"id"}}'

catocli mutation policy wanNetwork removeRule '{
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "wanNetworkRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
`wanNetworkRemoveRuleInput` [WanNetworkRemoveRuleInput] - (required) Parameters for this policy operation.
