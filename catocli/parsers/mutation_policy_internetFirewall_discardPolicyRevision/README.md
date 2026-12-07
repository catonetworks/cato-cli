
## CATO-CLI - mutation.policy.internetFirewall.discardPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.discardPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.discardPolicyRevision:

```bash
catocli mutation policy internetFirewall discardPolicyRevision -h

catocli mutation policy internetFirewall discardPolicyRevision <json>

catocli mutation policy internetFirewall discardPolicyRevision --json-file mutation.policy.internetFirewall.discardPolicyRevision.json

catocli mutation policy internetFirewall discardPolicyRevision '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyDiscardRevisionInput":{"id":"id"}}'

catocli mutation policy internetFirewall discardPolicyRevision '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyDiscardRevisionInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.discardPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyDiscardRevisionInput` [PolicyDiscardRevisionInput] - (required) Configuration supplied when working with policy discard revision.
