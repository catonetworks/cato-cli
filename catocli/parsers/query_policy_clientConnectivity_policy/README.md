
## CATO-CLI - query.policy.clientConnectivity.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.clientConnectivity.policy) for documentation on this operation.

### Usage for query.policy.clientConnectivity.policy:

```bash
catocli query policy clientConnectivity policy -h

catocli query policy clientConnectivity policy <json>

catocli query policy clientConnectivity policy --json-file query.policy.clientConnectivity.policy.json

catocli query policy clientConnectivity policy '{"clientConnectivityPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy clientConnectivity policy '{
    "clientConnectivityPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.clientConnectivity.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`clientConnectivityPolicyInput` [ClientConnectivityPolicyInput] - (required) Parameters for this policy operation.
