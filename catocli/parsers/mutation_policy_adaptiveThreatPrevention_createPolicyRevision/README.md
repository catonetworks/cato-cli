
## CATO-CLI - mutation.policy.adaptiveThreatPrevention.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.adaptiveThreatPrevention.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.adaptiveThreatPrevention.createPolicyRevision:

```bash
catocli mutation policy adaptiveThreatPrevention createPolicyRevision -h

catocli mutation policy adaptiveThreatPrevention createPolicyRevision <json>

catocli mutation policy adaptiveThreatPrevention createPolicyRevision --json-file mutation.policy.adaptiveThreatPrevention.createPolicyRevision.json

catocli mutation policy adaptiveThreatPrevention createPolicyRevision '{"adaptiveThreatPreventionPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy adaptiveThreatPrevention createPolicyRevision '{
    "adaptiveThreatPreventionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.adaptiveThreatPrevention.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`adaptiveThreatPreventionPolicyMutationInput` [AdaptiveThreatPreventionPolicyMutationInput] - (required) N/A
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) N/A
