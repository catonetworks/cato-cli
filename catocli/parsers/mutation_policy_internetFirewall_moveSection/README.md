
## CATO-CLI - mutation.policy.internetFirewall.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.moveSection) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.moveSection:

```bash
catocli mutation policy internetFirewall moveSection -h

catocli mutation policy internetFirewall moveSection <json>

catocli mutation policy internetFirewall moveSection --json-file mutation.policy.internetFirewall.moveSection.json

catocli mutation policy internetFirewall moveSection '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}}}'

catocli mutation policy internetFirewall moveSection '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Configuration supplied when working with policy move section.
