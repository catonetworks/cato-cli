
## CATO-CLI - mutation.policy.internetFirewall.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.updatePolicy:

```bash
catocli mutation policy internetFirewall updatePolicy -h

catocli mutation policy internetFirewall updatePolicy <json>

catocli mutation policy internetFirewall updatePolicy --json-file mutation.policy.internetFirewall.updatePolicy.json

catocli mutation policy internetFirewall updatePolicy '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"internetFirewallPolicyUpdateInput":{"state":"ENABLED"}}'

catocli mutation policy internetFirewall updatePolicy '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "internetFirewallPolicyUpdateInput": {
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`internetFirewallPolicyUpdateInput` [InternetFirewallPolicyUpdateInput] - (required) Configuration supplied when working with internet firewall policy update.
