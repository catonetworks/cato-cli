
## CATO-CLI - mutation.policy.wanFirewall.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.updateSection) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.updateSection:

```bash
catocli mutation policy wanFirewall updateSection -h

catocli mutation policy wanFirewall updateSection <json>

catocli mutation policy wanFirewall updateSection --json-file mutation.policy.wanFirewall.updateSection.json

catocli mutation policy wanFirewall updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanFirewall updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Configuration supplied when working with policy update section.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
