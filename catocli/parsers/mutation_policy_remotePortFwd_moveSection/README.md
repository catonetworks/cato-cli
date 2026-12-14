
## CATO-CLI - mutation.policy.remotePortFwd.moveSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.moveSection) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.moveSection:

```bash
catocli mutation policy remotePortFwd moveSection -h

catocli mutation policy remotePortFwd moveSection <json>

catocli mutation policy remotePortFwd moveSection --json-file mutation.policy.remotePortFwd.moveSection.json

catocli mutation policy remotePortFwd moveSection '{"policyMoveSectionInput":{"id":"id","to":{"position":"AFTER_SECTION","ref":"id"}},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd moveSection '{
    "policyMoveSectionInput": {
        "id": "id",
        "to": {
            "position": "AFTER_SECTION",
            "ref": "id"
        }
    },
    "remotePortFwdPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.remotePortFwd.moveSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyMoveSectionInput` [PolicyMoveSectionInput] - (required) Configuration supplied when working with policy move section.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
