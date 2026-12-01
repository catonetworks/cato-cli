
## CATO-CLI - mutation.policy.siteWebProxy.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.siteWebProxy.updateRule) for documentation on this operation.

### Usage for mutation.policy.siteWebProxy.updateRule:

```bash
catocli mutation policy siteWebProxy updateRule -h

catocli mutation policy siteWebProxy updateRule <json>

catocli mutation policy siteWebProxy updateRule --json-file mutation.policy.siteWebProxy.updateRule.json

catocli mutation policy siteWebProxy updateRule '{"siteWebProxyPolicyMutationInput":{"revision":{"id":"id"}},"siteWebProxyUpdateRuleInput":{"id":"id","rule":{"allowedDestinationProtocol":"HTTPS","associatedSite":[{"by":"ID","input":"string"}],"authenticationConfig":{"kerberosConfig":{"encryptedKeytab":"string","isEnabled":true},"method":"NONE"},"description":"string","enabled":true,"fqdn":"host.example.com","name":"string","port":443,"shouldAssociateWithAllSites":true}}}'

catocli mutation policy siteWebProxy updateRule '{
    "siteWebProxyPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "siteWebProxyUpdateRuleInput": {
        "id": "id",
        "rule": {
            "allowedDestinationProtocol": "HTTPS",
            "associatedSite": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "authenticationConfig": {
                "kerberosConfig": {
                    "encryptedKeytab": "string",
                    "isEnabled": true
                },
                "method": "NONE"
            },
            "description": "string",
            "enabled": true,
            "fqdn": "host.example.com",
            "name": "string",
            "port": 443,
            "shouldAssociateWithAllSites": true
        }
    }
}'
```

#### Operation Arguments for mutation.policy.siteWebProxy.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`siteWebProxyPolicyMutationInput` [SiteWebProxyPolicyMutationInput] - (required) N/A
`siteWebProxyUpdateRuleInput` [SiteWebProxyUpdateRuleInput] - (required) N/A
