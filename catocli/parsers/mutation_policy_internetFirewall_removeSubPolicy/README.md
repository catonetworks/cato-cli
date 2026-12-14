
## CATO-CLI - mutation.policy.internetFirewall.removeSubPolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.removeSubPolicy) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.removeSubPolicy:

```bash
catocli mutation policy internetFirewall removeSubPolicy -h

catocli mutation policy internetFirewall removeSubPolicy <json>

catocli mutation policy internetFirewall removeSubPolicy --json-file mutation.policy.internetFirewall.removeSubPolicy.json

catocli mutation policy internetFirewall removeSubPolicy '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"internetFirewallRemoveSubPolicyInput":{"ref":{"by":"ID","input":"string"}}}'

catocli mutation policy internetFirewall removeSubPolicy '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "internetFirewallRemoveSubPolicyInput": {
        "ref": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.removeSubPolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`internetFirewallRemoveSubPolicyInput` [InternetFirewallRemoveSubPolicyInput] - (required) Configuration supplied when working with internet firewall remove sub policy.
