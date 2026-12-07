
## CATO-CLI - mutation.policy.wanFirewall.removeSubPolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.removeSubPolicy) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.removeSubPolicy:

```bash
catocli mutation policy wanFirewall removeSubPolicy -h

catocli mutation policy wanFirewall removeSubPolicy <json>

catocli mutation policy wanFirewall removeSubPolicy --json-file mutation.policy.wanFirewall.removeSubPolicy.json

catocli mutation policy wanFirewall removeSubPolicy '{"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}},"wanFirewallRemoveSubPolicyInput":{"ref":{"by":"ID","input":"string"}}}'

catocli mutation policy wanFirewall removeSubPolicy '{
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "wanFirewallRemoveSubPolicyInput": {
        "ref": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.removeSubPolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`wanFirewallRemoveSubPolicyInput` [WanFirewallRemoveSubPolicyInput] - (required) Configuration supplied when working with wan firewall remove sub policy.
