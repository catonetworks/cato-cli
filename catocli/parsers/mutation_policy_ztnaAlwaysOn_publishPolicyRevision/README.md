
## CATO-CLI - mutation.policy.ztnaAlwaysOn.publishPolicyRevision:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.ztnaAlwaysOn.publishPolicyRevision) for documentation on this operation.

### Usage for mutation.policy.ztnaAlwaysOn.publishPolicyRevision:

```bash
catocli mutation policy ztnaAlwaysOn publishPolicyRevision -h

catocli mutation policy ztnaAlwaysOn publishPolicyRevision <json>

catocli mutation policy ztnaAlwaysOn publishPolicyRevision --json-file mutation.policy.ztnaAlwaysOn.publishPolicyRevision.json

catocli mutation policy ztnaAlwaysOn publishPolicyRevision '{"policyPublishRevisionInput":{"description":"string","name":"string"},"ztnaAlwaysOnPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy ztnaAlwaysOn publishPolicyRevision '{
    "policyPublishRevisionInput": {
        "description": "string",
        "name": "string"
    },
    "ztnaAlwaysOnPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.ztnaAlwaysOn.publishPolicyRevision ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyPublishRevisionInput` [PolicyPublishRevisionInput] - (required) The input that supplies the requested policy change or query options.
`ztnaAlwaysOnPolicyMutationInput` [ZtnaAlwaysOnPolicyMutationInput] - (required) Parameters for this policy operation.
