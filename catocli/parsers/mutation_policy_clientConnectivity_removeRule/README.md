
## CATO-CLI - mutation.policy.clientConnectivity.removeRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.clientConnectivity.removeRule) for documentation on this operation.

### Usage for mutation.policy.clientConnectivity.removeRule:

```bash
catocli mutation policy clientConnectivity removeRule -h

catocli mutation policy clientConnectivity removeRule <json>

catocli mutation policy clientConnectivity removeRule --json-file mutation.policy.clientConnectivity.removeRule.json

catocli mutation policy clientConnectivity removeRule '{"clientConnectivityPolicyMutationInput":{"revision":{"id":"id"}},"clientConnectivityRemoveRuleInput":{"id":"id"}}'

catocli mutation policy clientConnectivity removeRule '{
    "clientConnectivityPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "clientConnectivityRemoveRuleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.policy.clientConnectivity.removeRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`clientConnectivityPolicyMutationInput` [ClientConnectivityPolicyMutationInput] - (required) Parameters for this policy operation.
`clientConnectivityRemoveRuleInput` [ClientConnectivityRemoveRuleInput] - (required) The input that supplies the requested policy change or query options.
