
## CATO-CLI - mutation.policy.clientConnectivity.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.removeSection) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.removeSection:

```bash
catocli mutation policy clientConnectivity removeSection -h

catocli mutation policy clientConnectivity removeSection <json>

catocli mutation policy clientConnectivity removeSection --json-file mutation.policy.clientConnectivity.removeSection.json

catocli mutation policy clientConnectivity removeSection '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"policyRemoveSectionInput":{"id":"id"}}'

catocli mutation policy clientConnectivity removeSection '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyRemoveSectionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) The input that supplies the requested policy change or query options.
