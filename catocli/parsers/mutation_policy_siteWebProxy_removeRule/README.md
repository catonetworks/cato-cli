
## CATO-CLI - mutation.policy.siteWebProxy.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.siteWebProxy.removeRule) for documentation on this operation.

### Usage for mutation.policy.siteWebProxy.removeRule:

```bash
catocli mutation policy siteWebProxy removeRule -h

catocli mutation policy siteWebProxy removeRule <json>

catocli mutation policy siteWebProxy removeRule --json-file mutation.policy.siteWebProxy.removeRule.json

catocli mutation policy siteWebProxy removeRule '{"siteWebProxyPolicyMutationInput":{"revision":{"id":"id"}},"siteWebProxyRemoveRuleInput":{"id":"id"}}'

catocli mutation policy siteWebProxy removeRule '{
    "siteWebProxyPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "siteWebProxyRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.siteWebProxy.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`siteWebProxyPolicyMutationInput` [SiteWebProxyPolicyMutationInput] - (required) N/A
`siteWebProxyRemoveRuleInput` [SiteWebProxyRemoveRuleInput] - (required) N/A
