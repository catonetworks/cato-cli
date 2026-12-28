
## CATO-CLI - mutation.policy.clientConnectivity.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.updateSection) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.updateSection:

```bash
catocli mutation policy clientConnectivity updateSection -h

catocli mutation policy clientConnectivity updateSection <json>

catocli mutation policy clientConnectivity updateSection --json-file mutation.policy.clientConnectivity.updateSection.json

catocli mutation policy clientConnectivity updateSection '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy clientConnectivity updateSection '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) The input that supplies the requested policy change or query options.
