
## CATO-CLI - mutation.policy.wanFirewall.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.discardPolicyRevision:

```bash
catocli mutation policy wanFirewall discardPolicyRevision -h

catocli mutation policy wanFirewall discardPolicyRevision <json>

catocli mutation policy wanFirewall discardPolicyRevision --json-file mutation.policy.wanFirewall.discardPolicyRevision.json

catocli mutation policy wanFirewall discardPolicyRevision '{"policyDiscardRevisionInput":{"id":"id"},"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanFirewall discardPolicyRevision '{
    "policyDiscardRevisionInput": {
        "id": "id"
    },
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Configuration supplied when working with policy discard revision.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
