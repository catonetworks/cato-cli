
## CATO-CLI - mutation.policy.internetFirewall.createPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.createPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.createPolicyRevision:

```bash
catocli mutation policy internetFirewall createPolicyRevision -h

catocli mutation policy internetFirewall createPolicyRevision <json>

catocli mutation policy internetFirewall createPolicyRevision --json-file mutation.policy.internetFirewall.createPolicyRevision.json

catocli mutation policy internetFirewall createPolicyRevision '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyCreateRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy internetFirewall createPolicyRevision '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyCreateRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.createPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyCreateRevisionInput` [PolicyCreateRevisionInput] - (required) Configuration supplied when working with policy create revision.
