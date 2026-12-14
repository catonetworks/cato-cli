
## CATO-CLI - mutation.policy.wanFirewall.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.wanFirewall.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.wanFirewall.createPolicyRevision:

```bash
catocli mutation policy wanFirewall createPolicyRevision -h

catocli mutation policy wanFirewall createPolicyRevision <json>

catocli mutation policy wanFirewall createPolicyRevision --json-file mutation.policy.wanFirewall.createPolicyRevision.json

catocli mutation policy wanFirewall createPolicyRevision '{"policyCreateRevisionInput":{"description":"string","name":"string"},"wanFirewallPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy wanFirewall createPolicyRevision '{
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "wanFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.wanFirewall.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Configuration supplied when working with policy create revision.
`wanFirewallPolicyMutationInput` [WanFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
