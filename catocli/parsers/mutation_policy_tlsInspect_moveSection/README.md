
## CATO-CLI - mutation.policy.tlsInspect.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.moveSection) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.moveSection:

```bash
catocli mutation policy tlsInspect moveSection -h

catocli mutation policy tlsInspect moveSection <json>

catocli mutation policy tlsInspect moveSection --json-file mutation.policy.tlsInspect.moveSection.json

catocli mutation policy tlsInspect moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Identifies the section and its destination in the policy ordering.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
