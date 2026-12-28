
## CATO-CLI - mutation.policy.alert.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.addSection) for documentation on this operation.

### Usage for mutation.policy.alert.addSection:

```bash
catocli mutation policy alert addSection -h

catocli mutation policy alert addSection <json>

catocli mutation policy alert addSection --json-file mutation.policy.alert.addSection.json

catocli mutation policy alert addSection '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}}}'

catocli mutation policy alert addSection '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.alert.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Parameters for this policy operation.
