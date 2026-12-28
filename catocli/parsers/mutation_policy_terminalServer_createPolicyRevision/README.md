
## CATO-CLI - mutation.policy.terminalServer.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.terminalServer.createPolicyRevision:

```bash
catocli mutation policy terminalServer createPolicyRevision -h

catocli mutation policy terminalServer createPolicyRevision <json>

catocli mutation policy terminalServer createPolicyRevision --json-file mutation.policy.terminalServer.createPolicyRevision.json

catocli mutation policy terminalServer createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer createPolicyRevision '{
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
