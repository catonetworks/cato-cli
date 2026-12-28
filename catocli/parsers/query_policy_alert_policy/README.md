
## CATO-CLI - query.policy.alert.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.alert.policy) for documentation on this operation.

### Usage for query.policy.alert.policy:

```bash
catocli query policy alert policy -h

catocli query policy alert policy <json>

catocli query policy alert policy --json-file query.policy.alert.policy.json

catocli query policy alert policy '{"alertPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy alert policy '{
    "alertPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.alert.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`alertPolicyInput` [AlertPolicyInput] - (required) Parameters for this policy operation.
