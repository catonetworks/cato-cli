
## CATO-CLI - mutation.policy.ztnaAlwaysOn.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.addSection) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.addSection:

```bash
catocli mutation policy ztnaAlwaysOn addSection -h

catocli mutation policy ztnaAlwaysOn addSection <json>

catocli mutation policy ztnaAlwaysOn addSection --json-file mutation.policy.ztnaAlwaysOn.addSection.json

catocli mutation policy ztnaAlwaysOn addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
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

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
