
## CATO-CLI - mutation.policy.siteWebProxy.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.siteWebProxy.addRule) for documentation on this operation.

### Usage for mutation.policy.siteWebProxy.addRule:

```bash
catocli mutation policy siteWebProxy addRule -h

catocli mutation policy siteWebProxy addRule <json>

catocli mutation policy siteWebProxy addRule --json-file mutation.policy.siteWebProxy.addRule.json

catocli mutation policy siteWebProxy addRule '{"siteWebProxyAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"allowedDestinationProtocol":"HTTPS","associatedSite":[{"by":"ID","input":"string"}],"authenticationConfig":{"kerberosConfig":{"encryptedKeytab":"string","isEnabled":true},"method":"NONE"},"description":"string","enabled":true,"fqdn":"host.example.com","name":"string","port":443,"shouldAssociateWithAllSites":true}},"siteWebProxyPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy siteWebProxy addRule '{
    "siteWebProxyAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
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
    },
    "siteWebProxyPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.siteWebProxy.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`siteWebProxyAddRuleInput` [SiteWebProxyAddRuleInput] - (required) N/A
`siteWebProxyPolicyMutationInput` [SiteWebProxyPolicyMutationInput] - (required) N/A
