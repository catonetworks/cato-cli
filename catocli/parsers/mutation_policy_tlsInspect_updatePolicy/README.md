
## CATO-CLI - mutation.policy.tlsInspect.updatePolicy:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.tlsInspect.updatePolicy) for documentation on this operation.

### Usage for mutation.policy.tlsInspect.updatePolicy:

```bash
catocli mutation policy tlsInspect updatePolicy -h

catocli mutation policy tlsInspect updatePolicy <json>

catocli mutation policy tlsInspect updatePolicy --json-file mutation.policy.tlsInspect.updatePolicy.json

catocli mutation policy tlsInspect updatePolicy '{"tlsInspectPolicyMutationInput":{"revision":{"id":"id"}},"tlsInspectPolicyUpdateInput":{"additionalAttributes":{"defaultRuleAction":"INSPECT","defaultRuleUntrustedCertificateAction":"ALLOW"},"state":"ENABLED"}}'

catocli mutation policy tlsInspect updatePolicy '{
    "tlsInspectPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "tlsInspectPolicyUpdateInput": {
        "additionalAttributes": {
            "defaultRuleAction": "INSPECT",
            "defaultRuleUntrustedCertificateAction": "ALLOW"
        },
        "state": "ENABLED"
    }
}'
```

#### Operation Arguments for mutation.policy.tlsInspect.updatePolicy ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`tlsInspectPolicyMutationInput` [TlsInspectPolicyMutationInput] - (required) Parameters for this policy operation.
`tlsInspectPolicyUpdateInput` [TlsInspectPolicyUpdateInput] - (required) Supplies the account-level TLS Inspection policy settings to change.
