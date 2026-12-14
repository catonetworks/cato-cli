
## CATO-CLI - mutation.policy.wanNetwork.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.updatePolicy:

```bash
catocli mutation policy wanNetwork updatePolicy -h

catocli mutation policy wanNetwork updatePolicy <json>

catocli mutation policy wanNetwork updatePolicy --json-file mutation.policy.wanNetwork.updatePolicy.json

catocli mutation policy wanNetwork updatePolicy '{"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}},"wanNetworkPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy wanNetwork updatePolicy '{
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "wanNetworkPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyUpdateInput` [WanNetworkPolicyUpdateInput] - (required) Parameters for this policy operation.
