
## CATO-CLI - mutation.policy.terminalServer.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.removeSection) for documentation on this operation.

### Usage for mutation.policy.terminalServer.removeSection:

```bash
catocli mutation policy terminalServer removeSection -h

catocli mutation policy terminalServer removeSection <json>

catocli mutation policy terminalServer removeSection --json-file mutation.policy.terminalServer.removeSection.json

catocli mutation policy terminalServer removeSection '{"policyRemoveSectionInput":{"id":"id"},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
