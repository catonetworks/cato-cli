
## CATO-CLI - mutation.policy.applicationControl.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.moveSection) for documentation on this operation.

### Usage for mutation.policy.applicationControl.moveSection:

```bash
catocli mutation policy applicationControl moveSection -h

catocli mutation policy applicationControl moveSection <json>

catocli mutation policy applicationControl moveSection --json-file mutation.policy.applicationControl.moveSection.json

catocli mutation policy applicationControl moveSection '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}}}'

catocli mutation policy applicationControl moveSection '{
    "applicationControlPolicyMutationInput": {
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

#### Operation Arguments for mutation.policy.applicationControl.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Identifies the section and its destination in the policy ordering.
