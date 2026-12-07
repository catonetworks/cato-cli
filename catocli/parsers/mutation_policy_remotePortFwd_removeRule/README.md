
## CATO-CLI - mutation.policy.remotePortFwd.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.removeRule) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.removeRule:

```bash
catocli mutation policy remotePortFwd removeRule -h

catocli mutation policy remotePortFwd removeRule <json>

catocli mutation policy remotePortFwd removeRule --json-file mutation.policy.remotePortFwd.removeRule.json

catocli mutation policy remotePortFwd removeRule '{"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}},"remotePortFwdRemoveRuleInput":{"id":"id"}}'

catocli mutation policy remotePortFwd removeRule '{
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "remotePortFwdRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
`remotePortFwdRemoveRuleInput` [RemotePortFwdRemoveRuleInput] - (required) Configuration supplied when working with remote port fwd remove rule.
