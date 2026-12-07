
## CATO-CLI - mutation.policy.internetFirewall.moveRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.moveRule) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.moveRule:

```bash
catocli mutation policy internetFirewall moveRule -h

catocli mutation policy internetFirewall moveRule <json>

catocli mutation policy internetFirewall moveRule --json-file mutation.policy.internetFirewall.moveRule.json

catocli mutation policy internetFirewall moveRule '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyMoveRuleInput":{"id":"id","to":{"position":"AFTER_RULE","ref":"id"}}}'

catocli mutation policy internetFirewall moveRule '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyMoveRuleInput": {
        "id": "id",
        "to": {
            "position": "AFTER_RULE",
            "ref": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.moveRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyMoveRuleInput` [PolicyMoveRuleInput] - (required) Configuration supplied when working with policy move rule.
