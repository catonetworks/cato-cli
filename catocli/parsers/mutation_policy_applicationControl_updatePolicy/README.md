
## CATO-CLI - mutation.policy.applicationControl.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.applicationControl.updatePolicy:

```bash
catocli mutation policy applicationControl updatePolicy -h

catocli mutation policy applicationControl updatePolicy <json>

catocli mutation policy applicationControl updatePolicy --json-file mutation.policy.applicationControl.updatePolicy.json

catocli mutation policy applicationControl updatePolicy '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"applicationControlPolicyUpdateInput":{"additionalAttributes":{"dataControlEnabled":"ENABLED"},"state":"ENABLED"}}'

catocli mutation policy applicationControl updatePolicy '{
    "applicationControlPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "applicationControlPolicyUpdateInput": {
        "additionalAttributes": {
            "dataControlEnabled": "ENABLED"
        },
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.applicationControl.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`applicationControlPolicyUpdateInput` [ApplicationControlPolicyUpdateInput] - (required) Supplies the account-level Application Control policy settings to change.
