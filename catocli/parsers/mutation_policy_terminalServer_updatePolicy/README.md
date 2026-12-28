
## CATO-CLI - mutation.policy.terminalServer.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.terminalServer.updatePolicy:

```bash
catocli mutation policy terminalServer updatePolicy -h

catocli mutation policy terminalServer updatePolicy <json>

catocli mutation policy terminalServer updatePolicy --json-file mutation.policy.terminalServer.updatePolicy.json

catocli mutation policy terminalServer updatePolicy '{"terminalServerPolicyMutationInput":{"revision":{"id":"id"}},"terminalServerPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy terminalServer updatePolicy '{
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "terminalServerPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
`terminalServerPolicyUpdateInput` [TerminalServerPolicyUpdateInput] - (required) The input that supplies the requested policy change or query options.
