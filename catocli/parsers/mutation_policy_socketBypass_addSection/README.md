
## CATO-CLI - mutation.policy.socketBypass.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.addSection) for documentation on this operation.

### Usage for mutation.policy.socketBypass.addSection:

```bash
catocli mutation policy socketBypass addSection -h

catocli mutation policy socketBypass addSection <json>

catocli mutation policy socketBypass addSection --json-file mutation.policy.socketBypass.addSection.json

catocli mutation policy socketBypass addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"socketBypassPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy socketBypass addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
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

#### Operation Arguments for mutation.policy.socketBypass.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Parameters for this policy operation.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
