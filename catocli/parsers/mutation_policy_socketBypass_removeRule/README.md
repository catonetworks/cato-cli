
## CATO-CLI - mutation.policy.socketBypass.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.socketBypass.removeRule) for documentation on this operation.

### Usage for mutation.policy.socketBypass.removeRule:

```bash
catocli mutation policy socketBypass removeRule -h

catocli mutation policy socketBypass removeRule <json>

catocli mutation policy socketBypass removeRule --json-file mutation.policy.socketBypass.removeRule.json

catocli mutation policy socketBypass removeRule '{"socketBypassPolicyMutationInput":{"revision":{"id":"id"}},"socketBypassRemoveRuleInput":{"id":"id"}}'

catocli mutation policy socketBypass removeRule '{
    "socketBypassPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "socketBypassRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.socketBypass.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`socketBypassPolicyMutationInput` [SocketBypassPolicyMutationInput] - (required) Parameters for this policy operation.
`socketBypassRemoveRuleInput` [SocketBypassRemoveRuleInput] - (required) Parameters for this policy operation.
