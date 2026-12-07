
## CATO-CLI - mutation.policy.wanFirewall.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.removeRule) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.removeRule:

```bash
catocli mutation policy wanFirewall removeRule -h

catocli mutation policy wanFirewall removeRule <json>

catocli mutation policy wanFirewall removeRule --json-file mutation.policy.wanFirewall.removeRule.json

catocli mutation policy wanFirewall removeRule '{"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}},"wanFirewallRemoveRuleInput":{"id":"id"}}'

catocli mutation policy wanFirewall removeRule '{
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "wanFirewallRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`wanFirewallRemoveRuleInput` [WanFirewallRemoveRuleInput] - (required) Configuration supplied when working with wan firewall remove rule.
