
## CATO-CLI - mutation.policy.socketBypass.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.updateSection) for documentation on this operation.

### Usage for mutation.policy.socketBypass.updateSection:

```bash
catocli mutation policy socketBypass updateSection -h

catocli mutation policy socketBypass updateSection <json>

catocli mutation policy socketBypass updateSection --json-file mutation.policy.socketBypass.updateSection.json

catocli mutation policy socketBypass updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
