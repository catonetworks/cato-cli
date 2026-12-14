
## CATO-CLI - mutation.policy.wanNetwork.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.publishPolicyRevision:

```bash
catocli mutation policy wanNetwork publishPolicyRevision -h

catocli mutation policy wanNetwork publishPolicyRevision <json>

catocli mutation policy wanNetwork publishPolicyRevision --json-file mutation.policy.wanNetwork.publishPolicyRevision.json

catocli mutation policy wanNetwork publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
