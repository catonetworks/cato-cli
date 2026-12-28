
## CATO-CLI - mutation.policy.terminalServer.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.updateSection) for documentation on this operation.

### Usage for mutation.policy.terminalServer.updateSection:

```bash
catocli mutation policy terminalServer updateSection -h

catocli mutation policy terminalServer updateSection <json>

catocli mutation policy terminalServer updateSection --json-file mutation.policy.terminalServer.updateSection.json

catocli mutation policy terminalServer updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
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

#### Operation Arguments for mutation.policy.terminalServer.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
