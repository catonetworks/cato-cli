
## CATO-CLI - mutation.policy.alert.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.removeRule) for documentation on this operation.

### Usage for mutation.policy.alert.removeRule:

```bash
catocli mutation policy alert removeRule -h

catocli mutation policy alert removeRule <json>

catocli mutation policy alert removeRule --json-file mutation.policy.alert.removeRule.json

catocli mutation policy alert removeRule '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"alertRemoveRuleInput":{"id":"id"}}'

catocli mutation policy alert removeRule '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "alertRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.alert.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`alertRemoveRuleInput` [AlertRemoveRuleInput] - (required) Parameters for this policy operation.
