
## CATO-CLI - mutation.policy.terminalServer.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.moveSection) for documentation on this operation.

### Usage for mutation.policy.terminalServer.moveSection:

```bash
catocli mutation policy terminalServer moveSection -h

catocli mutation policy terminalServer moveSection <json>

catocli mutation policy terminalServer moveSection --json-file mutation.policy.terminalServer.moveSection.json

catocli mutation policy terminalServer moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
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

#### Operation Arguments for mutation.policy.terminalServer.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
