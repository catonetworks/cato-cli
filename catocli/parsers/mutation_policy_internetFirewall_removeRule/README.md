
## CATO-CLI - mutation.policy.internetFirewall.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.removeRule) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.removeRule:

```bash
catocli mutation policy internetFirewall removeRule -h

catocli mutation policy internetFirewall removeRule <json>

catocli mutation policy internetFirewall removeRule --json-file mutation.policy.internetFirewall.removeRule.json

catocli mutation policy internetFirewall removeRule '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"internetFirewallRemoveRuleInput":{"id":"id"}}'

catocli mutation policy internetFirewall removeRule '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "internetFirewallRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`internetFirewallRemoveRuleInput` [InternetFirewallRemoveRuleInput] - (required) Configuration supplied when working with internet firewall remove rule.
