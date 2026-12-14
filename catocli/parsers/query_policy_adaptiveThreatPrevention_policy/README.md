
## CATO-CLI - query.policy.adaptiveThreatPrevention.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.adaptiveThreatPrevention.policy) for documentation on this operation.

### Usage for query.policy.adaptiveThreatPrevention.policy:

```bash
catocli query policy adaptiveThreatPrevention policy -h

catocli query policy adaptiveThreatPrevention policy <json>

catocli query policy adaptiveThreatPrevention policy --json-file query.policy.adaptiveThreatPrevention.policy.json

catocli query policy adaptiveThreatPrevention policy '{"adaptiveThreatPreventionPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy adaptiveThreatPrevention policy '{
    "adaptiveThreatPreventionPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.adaptiveThreatPrevention.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`adaptiveThreatPreventionPolicyInput` [AdaptiveThreatPreventionPolicyInput] - (required) N/A
