
## CATO-CLI - mutation.policy.alert.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.alert.updatePolicy:

```bash
catocli mutation policy alert updatePolicy -h

catocli mutation policy alert updatePolicy <json>

catocli mutation policy alert updatePolicy --json-file mutation.policy.alert.updatePolicy.json

catocli mutation policy alert updatePolicy '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"alertPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy alert updatePolicy '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "alertPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.alert.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`alertPolicyUpdateInput` [AlertPolicyUpdateInput] - (required) Parameters for this policy operation.
