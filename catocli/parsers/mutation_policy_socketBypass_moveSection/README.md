
## CATO-CLI - mutation.policy.socketBypass.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.moveSection) for documentation on this operation.

### Usage for mutation.policy.socketBypass.moveSection:

```bash
catocli mutation policy socketBypass moveSection -h

catocli mutation policy socketBypass moveSection <json>

catocli mutation policy socketBypass moveSection --json-file mutation.policy.socketBypass.moveSection.json

catocli mutation policy socketBypass moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
