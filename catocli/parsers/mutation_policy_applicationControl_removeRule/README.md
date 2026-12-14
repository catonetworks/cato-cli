
## CATO-CLI - mutation.policy.applicationControl.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.applicationControl.removeRule) for documentation on this operation.

### Usage for mutation.policy.applicationControl.removeRule:

```bash
catocli mutation policy applicationControl removeRule -h

catocli mutation policy applicationControl removeRule <json>

catocli mutation policy applicationControl removeRule --json-file mutation.policy.applicationControl.removeRule.json

catocli mutation policy applicationControl removeRule '{"applicationControlPolicyMutationInput":{"revision":{"id":"id"}},"applicationControlRemoveRuleInput":{"id":"id"}}'

catocli mutation policy applicationControl removeRule '{
    "applicationControlPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "applicationControlRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.applicationControl.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`applicationControlPolicyMutationInput` [ApplicationControlPolicyMutationInput] - (required) Parameters for this policy operation.
`applicationControlRemoveRuleInput` [ApplicationControlRemoveRuleInput] - (required) Identifies the Application Control rule to remove.
