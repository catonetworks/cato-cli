
## CATO-CLI - mutation.policy.terminalServer.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.updateRule) for documentation on this operation.

### Usage for mutation.policy.terminalServer.updateRule:

```bash
catocli mutation policy terminalServer updateRule -h

catocli mutation policy terminalServer updateRule <json>

catocli mutation policy terminalServer updateRule --json-file mutation.policy.terminalServer.updateRule.json

catocli mutation policy terminalServer updateRule '{"terminalServerPolicyMutationInput":{"revision":{"id":"id"}},"terminalServerUpdateRuleInput":{"id":"id","rule":{"allowedHostIP":{"by":"ID","input":"string"},"description":"string","enabled":true,"excludeTraffic":[{"by":"ID","input":"string"}],"name":"string"}}}'

catocli mutation policy terminalServer updateRule '{
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "terminalServerUpdateRuleInput": {
        "id": "id",
        "rule": {
            "allowedHostIP": {
                "by": "ID",
                "input": "string"
            },
            "description": "string",
            "enabled": true,
            "excludeTraffic": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
`terminalServerUpdateRuleInput` [TerminalServerUpdateRuleInput] - (required) The input that supplies the requested policy change or query options.
