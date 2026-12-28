
## CATO-CLI - mutation.policy.ztnaAlwaysOn.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.removeSection) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.removeSection:

```bash
catocli mutation policy ztnaAlwaysOn removeSection -h

catocli mutation policy ztnaAlwaysOn removeSection <json>

catocli mutation policy ztnaAlwaysOn removeSection --json-file mutation.policy.ztnaAlwaysOn.removeSection.json

catocli mutation policy ztnaAlwaysOn removeSection '{"policyRemoveSectionInput":{"id":"id"},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
