
## CATO-CLI - mutation.policy.terminalServer.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.addRule) for documentation on this operation.

### Usage for mutation.policy.terminalServer.addRule:

```bash
catocli mutation policy terminalServer addRule -h

catocli mutation policy terminalServer addRule <json>

catocli mutation policy terminalServer addRule --json-file mutation.policy.terminalServer.addRule.json

catocli mutation policy terminalServer addRule '{"terminalServerAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"allowedHostIP":{"by":"ID","input":"string"},"description":"string","enabled":true,"excludeTraffic":[{"by":"ID","input":"string"}],"name":"string"}},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer addRule '{
    "terminalServerAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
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
    },
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`terminalServerAddRuleInput` [TerminalServerAddRuleInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
