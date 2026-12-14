
## CATO-CLI - mutation.policy.tlsInspect.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.updateSection) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.updateSection:

```bash
catocli mutation policy tlsInspect updateSection -h

catocli mutation policy tlsInspect updateSection <json>

catocli mutation policy tlsInspect updateSection --json-file mutation.policy.tlsInspect.updateSection.json

catocli mutation policy tlsInspect updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Identifies the policy section and supplies the fields to change.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
