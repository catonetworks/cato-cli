
## CATO-CLI - query.policy.siteWebProxy.policy:
[Click here](https://api.catonetworks.com/documentation/#query-query.policy.siteWebProxy.policy) for documentation on this operation.

### Usage for query.policy.siteWebProxy.policy:

```bash
catocli query policy siteWebProxy policy -h

catocli query policy siteWebProxy policy <json>

catocli query policy siteWebProxy policy --json-file query.policy.siteWebProxy.policy.json

catocli query policy siteWebProxy policy '{"siteWebProxyPolicyInput":{"revision":{"id":"id","type":"PRIVATE"}}}'

catocli query policy siteWebProxy policy '{
    "siteWebProxyPolicyInput": {
        "revision": {
            "id": "id",
            "type": "PRIVATE"
        }
    }
}'
```

#### Operation Arguments for query.policy.siteWebProxy.policy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is requested.
`siteWebProxyPolicyInput` [SiteWebProxyPolicyInput] - (required) N/A
