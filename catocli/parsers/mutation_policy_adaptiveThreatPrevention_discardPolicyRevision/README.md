
## CATO-CLI - mutation.policy.adaptiveThreatPrevention.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.adaptiveThreatPrevention.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.adaptiveThreatPrevention.discardPolicyRevision:

```bash
catocli mutation policy adaptiveThreatPrevention discardPolicyRevision -h

catocli mutation policy adaptiveThreatPrevention discardPolicyRevision <json>

catocli mutation policy adaptiveThreatPrevention discardPolicyRevision --json-file mutation.policy.adaptiveThreatPrevention.discardPolicyRevision.json

catocli mutation policy adaptiveThreatPrevention discardPolicyRevision '{"adaptiveThreatPreventionPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy adaptiveThreatPrevention discardPolicyRevision '{
    "adaptiveThreatPreventionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.adaptiveThreatPrevention.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`adaptiveThreatPreventionPolicyMutationInput` [AdaptiveThreatPreventionPolicyMutationInput] - (required) N/A
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) N/A
