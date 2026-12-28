
## CATO-CLI - mutation.policy.privateAccess.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.privateAccess.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.privateAccess.updatePolicy:

```bash
catocli mutation policy privateAccess updatePolicy -h

catocli mutation policy privateAccess updatePolicy <json>

catocli mutation policy privateAccess updatePolicy --json-file mutation.policy.privateAccess.updatePolicy.json

catocli mutation policy privateAccess updatePolicy '{"privateAccessPolicyMutationInput":{"revision":{"id":"id"}},"privateAccessPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy privateAccess updatePolicy '{
    "privateAccessPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "privateAccessPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.privateAccess.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`privateAccessPolicyMutationInput` [PrivateAccessPolicyMutationInput] - (required) Parameters for this policy operation.
`privateAccessPolicyUpdateInput` [PrivateAccessPolicyUpdateInput] - (required) The input that supplies the requested policy change or query options.
