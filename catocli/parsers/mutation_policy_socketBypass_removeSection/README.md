
## CATO-CLI - mutation.policy.socketBypass.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.removeSection) for documentation on this operation.

### Usage for mutation.policy.socketBypass.removeSection:

```bash
catocli mutation policy socketBypass removeSection -h

catocli mutation policy socketBypass removeSection <json>

catocli mutation policy socketBypass removeSection --json-file mutation.policy.socketBypass.removeSection.json

catocli mutation policy socketBypass removeSection '{"policyRemoveSectionInput":{"id":"id"},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
