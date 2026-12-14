
## CATO-CLI - mutation.policy.wanNetwork.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanNetwork.addSection) for documentation on this operation.

### Usage for mutation.policy.wanNetwork.addSection:

```bash
catocli mutation policy wanNetwork addSection -h

catocli mutation policy wanNetwork addSection <json>

catocli mutation policy wanNetwork addSection --json-file mutation.policy.wanNetwork.addSection.json

catocli mutation policy wanNetwork addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"wanNetworkPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanNetwork addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
        "section": {
            "name": "string"
        }
    },
    "wanNetworkPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanNetwork.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Parameters for this policy operation.
`wanNetworkPolicyMutationInput` [WanNetworkPolicyMutationInput] - (required) Parameters for this policy operation.
