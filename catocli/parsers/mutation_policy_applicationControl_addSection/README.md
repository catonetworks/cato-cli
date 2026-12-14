
## CATO-CLI - mutation.policy.applicationControl.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.addSection) for documentation on this operation.

### Usage for mutation.policy.applicationControl.addSection:

```bash
catocli mutation policy applicationControl addSection -h

catocli mutation policy applicationControl addSection <json>

catocli mutation policy applicationControl addSection --json-file mutation.policy.applicationControl.addSection.json

catocli mutation policy applicationControl addSection '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}}}'

catocli mutation policy applicationControl addSection '{
    "applicationControlPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.applicationControl.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Defines the policy section and its placement.
