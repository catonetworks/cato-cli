
## CATO-CLI - mutation.policy.terminalServer.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.moveRule) for documentation on this operation.

### Usage for mutation.policy.terminalServer.moveRule:

```bash
catocli mutation policy terminalServer moveRule -h

catocli mutation policy terminalServer moveRule <json>

catocli mutation policy terminalServer moveRule --json-file mutation.policy.terminalServer.moveRule.json

catocli mutation policy terminalServer moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
