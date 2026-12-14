
## CATO-CLI - mutation.policy.wanNetwork.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.createPolicyRevision:

```bash
catocli mutation policy wanNetwork createPolicyRevision -h

catocli mutation policy wanNetwork createPolicyRevision <json>

catocli mutation policy wanNetwork createPolicyRevision --json-file mutation.policy.wanNetwork.createPolicyRevision.json

catocli mutation policy wanNetwork createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork createPolicyRevision '{
    "policyCreateRevisionInput": {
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

#### Operation Arguments for mutation.policy.wanNetwork.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
