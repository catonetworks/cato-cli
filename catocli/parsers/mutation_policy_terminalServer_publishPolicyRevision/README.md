
## CATO-CLI - mutation.policy.terminalServer.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.terminalServer.publishPolicyRevision:

```bash
catocli mutation policy terminalServer publishPolicyRevision -h

catocli mutation policy terminalServer publishPolicyRevision <json>

catocli mutation policy terminalServer publishPolicyRevision --json-file mutation.policy.terminalServer.publishPolicyRevision.json

catocli mutation policy terminalServer publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer publishPolicyRevision '{
    "policyPublishRevisionInput": {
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

#### Operation Arguments for mutation.policy.terminalServer.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
