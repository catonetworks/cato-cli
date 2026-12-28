
## CATO-CLI - mutation.policy.clientConnectivity.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.moveSection) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.moveSection:

```bash
catocli mutation policy clientConnectivity moveSection -h

catocli mutation policy clientConnectivity moveSection <json>

catocli mutation policy clientConnectivity moveSection --json-file mutation.policy.clientConnectivity.moveSection.json

catocli mutation policy clientConnectivity moveSection '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}}}'

catocli mutation policy clientConnectivity moveSection '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) The input that supplies the requested policy change or query options.
