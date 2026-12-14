
## CATO-CLI - query.policy.socketBypass.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.socketBypass.policy) for documentation on this operation.

### Usage for query.policy.socketBypass.policy:

```bash
catocli query policy socketBypass policy -h

catocli query policy socketBypass policy <json>

catocli query policy socketBypass policy --json-file query.policy.socketBypass.policy.json

catocli query policy socketBypass policy '{"socketBypassPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy socketBypass policy '{
    "socketBypassPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.socketBypass.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`socketBypassPolicyInput` [SocketBypassPolicyInput] - (required) Parameters for this policy operation.
