
## CATO-CLI - mutation.policy.tlsInspect.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.removeSection) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.removeSection:

```bash
catocli mutation policy tlsInspect removeSection -h

catocli mutation policy tlsInspect removeSection <json>

catocli mutation policy tlsInspect removeSection --json-file mutation.policy.tlsInspect.removeSection.json

catocli mutation policy tlsInspect removeSection '{"policyRemoveSectionInput":{"id":"id"},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Identifies the policy section to remove.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
