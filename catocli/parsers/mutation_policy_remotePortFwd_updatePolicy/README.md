
## CATO-CLI - mutation.policy.remotePortFwd.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.updatePolicy:

```bash
catocli mutation policy remotePortFwd updatePolicy -h

catocli mutation policy remotePortFwd updatePolicy <json>

catocli mutation policy remotePortFwd updatePolicy --json-file mutation.policy.remotePortFwd.updatePolicy.json

catocli mutation policy remotePortFwd updatePolicy '{"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}},"remotePortFwdPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy remotePortFwd updatePolicy '{
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "remotePortFwdPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
`remotePortFwdPolicyUpdateInput` [RemotePortFwdPolicyUpdateInput] - (required) Configuration supplied when working with remote port fwd policy update.
