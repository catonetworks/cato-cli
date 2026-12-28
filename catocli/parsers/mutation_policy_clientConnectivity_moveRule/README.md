
## CATO-CLI - mutation.policy.clientConnectivity.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.moveRule) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.moveRule:

```bash
catocli mutation policy clientConnectivity moveRule -h

catocli mutation policy clientConnectivity moveRule <json>

catocli mutation policy clientConnectivity moveRule --json-file mutation.policy.clientConnectivity.moveRule.json

catocli mutation policy clientConnectivity moveRule '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy clientConnectivity moveRule '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
