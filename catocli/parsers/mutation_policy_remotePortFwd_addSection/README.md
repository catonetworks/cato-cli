
## CATO-CLI - mutation.policy.remotePortFwd.addSection:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.remotePortFwd.addSection) for documentation on this operation.

### Usage for mutation.policy.remotePortFwd.addSection:

```bash
catocli mutation policy remotePortFwd addSection -h

catocli mutation policy remotePortFwd addSection <json>

catocli mutation policy remotePortFwd addSection --json-file mutation.policy.remotePortFwd.addSection.json

catocli mutation policy remotePortFwd addSection '{"policyAddSectionInput":{"at":{"position":"AFTER_SECTION","ref":"id"},"section":{"name":"string"}},"remotePortFwdPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy remotePortFwd addSection '{
    "policyAddSectionInput": {
        "at": {
            "position": "AFTER_SECTION",
            "ref": "id"
        },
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

#### Operation Arguments for mutation.policy.remotePortFwd.addSection ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`policyAddSectionInput` [PolicyAddSectionInput] - (required) Configuration supplied when working with policy add section.
`remotePortFwdPolicyMutationInput` [RemotePortFwdPolicyMutationInput] - (required) Parameters for this policy operation.
