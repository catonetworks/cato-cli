
## CATO-CLI - mutation.policy.wanNetwork.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.discardPolicyRevision:

```bash
catocli mutation policy wanNetwork discardPolicyRevision -h

catocli mutation policy wanNetwork discardPolicyRevision <json>

catocli mutation policy wanNetwork discardPolicyRevision --json-file mutation.policy.wanNetwork.discardPolicyRevision.json

catocli mutation policy wanNetwork discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
