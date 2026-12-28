
## CATO-CLI - mutation.policy.ztnaAlwaysOn.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.updatePolicy:

```bash
catocli mutation policy ztnaAlwaysOn updatePolicy -h

catocli mutation policy ztnaAlwaysOn updatePolicy <json>

catocli mutation policy ztnaAlwaysOn updatePolicy --json-file mutation.policy.ztnaAlwaysOn.updatePolicy.json

catocli mutation policy ztnaAlwaysOn updatePolicy '{"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}},"ztnaAlwaysOnPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy ztnaAlwaysOn updatePolicy '{
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "ztnaAlwaysOnPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
`ztnaAlwaysOnPolicyUpdateInput` [ZtnaAlwaysOnPolicyUpdateInput] - (required) The input that supplies the requested policy change or query options.
