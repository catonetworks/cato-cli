
## CATO-CLI - mutation.policy.internetFirewall.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.updateSection) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.updateSection:

```bash
catocli mutation policy internetFirewall updateSection -h

catocli mutation policy internetFirewall updateSection <json>

catocli mutation policy internetFirewall updateSection --json-file mutation.policy.internetFirewall.updateSection.json

catocli mutation policy internetFirewall updateSection '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}}}'

catocli mutation policy internetFirewall updateSection '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Configuration supplied when working with policy update section.
