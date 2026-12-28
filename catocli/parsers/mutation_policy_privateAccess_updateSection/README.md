
## CATO-CLI - mutation.policy.privateAccess.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.privateAccess.updateSection) for documentation on this operation.

### Usage for mutation.policy.privateAccess.updateSection:

```bash
catocli mutation policy privateAccess updateSection -h

catocli mutation policy privateAccess updateSection <json>

catocli mutation policy privateAccess updateSection --json-file mutation.policy.privateAccess.updateSection.json

catocli mutation policy privateAccess updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"privateAccessPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy privateAccess updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "privateAccessPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.privateAccess.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) The input that supplies the requested policy change or query options.
`privateAccessPolicyMutationInput` [PrivateAccessPolicyMutationInput] - (required) Parameters for this policy operation.
