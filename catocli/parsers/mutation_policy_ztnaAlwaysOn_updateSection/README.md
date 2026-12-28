
## CATO-CLI - mutation.policy.ztnaAlwaysOn.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.updateSection) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.updateSection:

```bash
catocli mutation policy ztnaAlwaysOn updateSection -h

catocli mutation policy ztnaAlwaysOn updateSection <json>

catocli mutation policy ztnaAlwaysOn updateSection --json-file mutation.policy.ztnaAlwaysOn.updateSection.json

catocli mutation policy ztnaAlwaysOn updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
