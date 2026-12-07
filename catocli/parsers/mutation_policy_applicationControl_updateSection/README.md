
## CATO-CLI - mutation.policy.applicationControl.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.updateSection) for documentation on this operation.

### Usage for mutation.policy.applicationControl.updateSection:

```bash
catocli mutation policy applicationControl updateSection -h

catocli mutation policy applicationControl updateSection <json>

catocli mutation policy applicationControl updateSection --json-file mutation.policy.applicationControl.updateSection.json

catocli mutation policy applicationControl updateSection '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy applicationControl updateSection '{
    "applicationControlPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.applicationControl.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Identifies the policy section and supplies the fields to change.
