
## CATO-CLI - mutation.policy.tlsInspect.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.addSection) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.addSection:

```bash
catocli mutation policy tlsInspect addSection -h

catocli mutation policy tlsInspect addSection <json>

catocli mutation policy tlsInspect addSection --json-file mutation.policy.tlsInspect.addSection.json

catocli mutation policy tlsInspect addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy tlsInspect addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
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

#### Operation Arguments for mutation.policy.tlsInspect.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Defines the policy section and its placement.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
