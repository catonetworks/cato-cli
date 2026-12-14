
## CATO-CLI - mutation.policy.tlsInspect.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.removeRule) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.removeRule:

```bash
catocli mutation policy tlsInspect removeRule -h

catocli mutation policy tlsInspect removeRule <json>

catocli mutation policy tlsInspect removeRule --json-file mutation.policy.tlsInspect.removeRule.json

catocli mutation policy tlsInspect removeRule '{"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}},"tlsInspectRemoveRuleInput":{"id":"id"}}'

catocli mutation policy tlsInspect removeRule '{
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "tlsInspectRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
`tlsInspectRemoveRuleInput` [TlsInspectRemoveRuleInput] - (required) Identifies the TLS Inspection rule to remove.
