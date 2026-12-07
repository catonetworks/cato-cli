
## CATO-CLI - mutation.policy.remotePortFwd.updateSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.updateSection) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.updateSection:

```bash
catocli mutation policy remotePortFwd updateSection -h

catocli mutation policy remotePortFwd updateSection <json>

catocli mutation policy remotePortFwd updateSection --json-file mutation.policy.remotePortFwd.updateSection.json

catocli mutation policy remotePortFwd updateSection '{"policyUpdateSectionInput":{"id":"id","section":{"name":"string"}},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd updateSection '{
    "policyUpdateSectionInput": {
        "id": "id",
        "section": {
            "name": "string"
        }
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.updateSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyUpdateSectionInput` [PolicyUpdateSectionInput] - (required) Configuration supplied when working with policy update section.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
