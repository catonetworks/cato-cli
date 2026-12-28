
## CATO-CLI - mutation.policy.alert.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.removeSection) for documentation on this operation.

### Usage for mutation.policy.alert.removeSection:

```bash
catocli mutation policy alert removeSection -h

catocli mutation policy alert removeSection <json>

catocli mutation policy alert removeSection --json-file mutation.policy.alert.removeSection.json

catocli mutation policy alert removeSection '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyRemoveSectionInput":{"id":"id"}}'

catocli mutation policy alert removeSection '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyRemoveSectionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.alert.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Parameters for this policy operation.
