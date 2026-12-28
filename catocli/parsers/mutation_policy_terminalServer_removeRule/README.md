
## CATO-CLI - mutation.policy.terminalServer.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.removeRule) for documentation on this operation.

### Usage for mutation.policy.terminalServer.removeRule:

```bash
catocli mutation policy terminalServer removeRule -h

catocli mutation policy terminalServer removeRule <json>

catocli mutation policy terminalServer removeRule --json-file mutation.policy.terminalServer.removeRule.json

catocli mutation policy terminalServer removeRule '{"terminalServerPolicyMutationInput":{"revision":{"id":"id"}},"terminalServerRemoveRuleInput":{"id":"id"}}'

catocli mutation policy terminalServer removeRule '{
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "terminalServerRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
`terminalServerRemoveRuleInput` [TerminalServerRemoveRuleInput] - (required) The input that supplies the requested policy change or query options.
