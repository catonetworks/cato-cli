
## CATO-CLI - mutation.policy.remotePortFwd.removeSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.removeSection) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.removeSection:

```bash
catocli mutation policy remotePortFwd removeSection -h

catocli mutation policy remotePortFwd removeSection <json>

catocli mutation policy remotePortFwd removeSection --json-file mutation.policy.remotePortFwd.removeSection.json

catocli mutation policy remotePortFwd removeSection '{"policyRemoveSectionInput":{"id":"id"},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd removeSection '{
    "policyRemoveSectionInput": {
        "id": "id"
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.removeSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyRemoveSectionInput` [PolicyRemoveSectionInput] - (required) Configuration supplied when working with policy remove section.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
