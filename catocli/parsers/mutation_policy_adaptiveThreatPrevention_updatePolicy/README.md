
## CATO-CLI - mutation.policy.adaptiveThreatPrevention.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.adaptiveThreatPrevention.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.adaptiveThreatPrevention.updatePolicy:

```bash
catocli mutation policy adaptiveThreatPrevention updatePolicy -h

catocli mutation policy adaptiveThreatPrevention updatePolicy <json>

catocli mutation policy adaptiveThreatPrevention updatePolicy --json-file mutation.policy.adaptiveThreatPrevention.updatePolicy.json

catocli mutation policy adaptiveThreatPrevention updatePolicy '{"adaptiveThreatPreventionPolicyMutationInput":{"revision":{"id":"id"}},"adaptiveThreatPreventionPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy adaptiveThreatPrevention updatePolicy '{
    "adaptiveThreatPreventionPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "adaptiveThreatPreventionPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.adaptiveThreatPrevention.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`adaptiveThreatPreventionPolicyMutationInput` [AdaptiveThreatPreventionPolicyMutationInput] - (required) N/A
`adaptiveThreatPreventionPolicyUpdateInput` [AdaptiveThreatPreventionPolicyUpdateInput] - (required) N/A
