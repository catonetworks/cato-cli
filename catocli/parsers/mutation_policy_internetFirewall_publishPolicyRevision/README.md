
## CATO-CLI - mutation.policy.internetFirewall.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.internetFirewall.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.internetFirewall.publishPolicyRevision:

```bash
catocli mutation policy internetFirewall publishPolicyRevision -h

catocli mutation policy internetFirewall publishPolicyRevision <json>

catocli mutation policy internetFirewall publishPolicyRevision --json-file mutation.policy.internetFirewall.publishPolicyRevision.json

catocli mutation policy internetFirewall publishPolicyRevision '{"internetFirewallPolicyMutationInput":{"revision":{"id":"id"}},"policyPublishRevisionInput":{"description":"string","name":"string"}}'

catocli mutation policy internetFirewall publishPolicyRevision '{
    "internetFirewallPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.policy.internetFirewall.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`internetFirewallPolicyMutationInput` [InternetFirewallPolicyMutationInput] - (required) Parameters for this policy operation.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) Configuration supplied when working with policy publish revision.
