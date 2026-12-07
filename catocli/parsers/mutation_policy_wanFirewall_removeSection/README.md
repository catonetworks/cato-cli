
## CATO-CLI - mutation.policy.wanFirewall.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.removeSection) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.removeSection:

```bash
catocli mutation policy wanFirewall removeSection -h

catocli mutation policy wanFirewall removeSection <json>

catocli mutation policy wanFirewall removeSection --json-file mutation.policy.wanFirewall.removeSection.json

catocli mutation policy wanFirewall removeSection '{"policyRemoveSectionInput":{"id":"id"},"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanFirewall removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Configuration supplied when working with policy remove section.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
