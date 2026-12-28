
## CATO-CLI - mutation.policy.alert.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.updateSection) for documentation on this operation.

### Usage for mutation.policy.alert.updateSection:

```bash
catocli mutation policy alert updateSection -h

catocli mutation policy alert updateSection <json>

catocli mutation policy alert updateSection --json-file mutation.policy.alert.updateSection.json

catocli mutation policy alert updateSection '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy alert updateSection '{
    "alertPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.alert.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Parameters for this policy operation.
