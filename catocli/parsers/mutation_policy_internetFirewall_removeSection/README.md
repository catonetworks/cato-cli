
## CATO-CLI - mutation.policy.internetFirewall.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.removeSection) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.removeSection:

```bash
catocli mutation policy internetFirewall removeSection -h

catocli mutation policy internetFirewall removeSection <json>

catocli mutation policy internetFirewall removeSection --json-file mutation.policy.internetFirewall.removeSection.json

catocli mutation policy internetFirewall removeSection '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyRemoveSectionInput":{"id":"id"}}'

catocli mutation policy internetFirewall removeSection '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyRemoveSectionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Configuration supplied when working with policy remove section.
