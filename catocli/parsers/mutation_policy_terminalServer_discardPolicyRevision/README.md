
## CATO-CLI - mutation.policy.terminalServer.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.terminalServer.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.terminalServer.discardPolicyRevision:

```bash
catocli mutation policy terminalServer discardPolicyRevision -h

catocli mutation policy terminalServer discardPolicyRevision <json>

catocli mutation policy terminalServer discardPolicyRevision --json-file mutation.policy.terminalServer.discardPolicyRevision.json

catocli mutation policy terminalServer discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"terminalServerPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy terminalServer discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "terminalServerPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.terminalServer.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) The input that supplies the requested policy change or query options.
`terminalServerPolicyMutationInput` [TerminalServerPolicyMutationInput] - (required) Parameters for this policy operation.
