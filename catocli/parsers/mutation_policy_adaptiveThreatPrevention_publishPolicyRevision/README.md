
## CATO-CLI - mutation.policy.adaptiveThreatPrevention.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.adaptiveThreatPrevention.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.adaptiveThreatPrevention.publishPolicyRevision:

```bash
catocli mutation policy adaptiveThreatPrevention publishPolicyRevision -h

catocli mutation policy adaptiveThreatPrevention publishPolicyRevision <json>

catocli mutation policy adaptiveThreatPrevention publishPolicyRevision --json-file mutation.policy.adaptiveThreatPrevention.publishPolicyRevision.json

catocli mutation policy adaptiveThreatPrevention publishPolicyRevision '{"adaptiveThreatPreventionPolicyMutationInput":{"revision":{"id":"id"}},"policyPublishRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy adaptiveThreatPrevention publishPolicyRevision '{
    "adaptiveThreatPreventionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.adaptiveThreatPrevention.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`adaptiveThreatPreventionPolicyMutationInput` [AdaptiveThreatPreventionPolicyMutationInput] - (required) N/A
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) N/A
