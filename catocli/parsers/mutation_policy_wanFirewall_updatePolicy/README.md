
## CATO-CLI - mutation.policy.wanFirewall.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.updatePolicy:

```bash
catocli mutation policy wanFirewall updatePolicy -h

catocli mutation policy wanFirewall updatePolicy <json>

catocli mutation policy wanFirewall updatePolicy --json-file mutation.policy.wanFirewall.updatePolicy.json

catocli mutation policy wanFirewall updatePolicy '{"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}},"wanFirewallPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy wanFirewall updatePolicy '{
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "wanFirewallPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`wanFirewallPolicyUpdateInput` [WanFirewallPolicyUpdateInput] - (required) Configuration supplied when working with wan firewall policy update.
