
## CATO-CLI - mutation.policy.remotePortFwd.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.moveRule) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.moveRule:

```bash
catocli mutation policy remotePortFwd moveRule -h

catocli mutation policy remotePortFwd moveRule <json>

catocli mutation policy remotePortFwd moveRule --json-file mutation.policy.remotePortFwd.moveRule.json

catocli mutation policy remotePortFwd moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Configuration supplied when working with policy move rule.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
