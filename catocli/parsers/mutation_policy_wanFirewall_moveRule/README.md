
## CATO-CLI - mutation.policy.wanFirewall.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.moveRule) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.moveRule:

```bash
catocli mutation policy wanFirewall moveRule -h

catocli mutation policy wanFirewall moveRule <json>

catocli mutation policy wanFirewall moveRule --json-file mutation.policy.wanFirewall.moveRule.json

catocli mutation policy wanFirewall moveRule '{"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}},"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanFirewall moveRule '{
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    },
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Configuration supplied when working with policy move rule.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
