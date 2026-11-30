
## CATO-CLI - mutation.policy.siteWebProxy.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.siteWebProxy.updateSection) for documentation on this operation.

### Usage for mutation.policy.siteWebProxy.updateSection:

```bash
catocli mutation policy siteWebProxy updateSection -h

catocli mutation policy siteWebProxy updateSection <json>

catocli mutation policy siteWebProxy updateSection --json-file mutation.policy.siteWebProxy.updateSection.json

catocli mutation policy siteWebProxy updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"siteWebProxyPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy siteWebProxy updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "siteWebProxyPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.siteWebProxy.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) N/A
`siteWebProxyPolicyMutationInput` [SiteWebProxyPolicyMutationInput] - (required) N/A
