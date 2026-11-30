
## CATO-CLI - query.policy.splitTunnel.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.splitTunnel.policy) for documentation on this operation.

### Usage for query.policy.splitTunnel.policy:

```bash
catocli query policy splitTunnel policy -h

catocli query policy splitTunnel policy <json>

catocli query policy splitTunnel policy --json-file query.policy.splitTunnel.policy.json

catocli query policy splitTunnel policy '{"splitTunnelPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy splitTunnel policy '{
    "splitTunnelPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.splitTunnel.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`splitTunnelPolicyInput` [SplitTunnelPolicyInput] - (required) Parameters for this policy operation.
