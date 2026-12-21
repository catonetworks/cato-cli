
## CATO-CLI - mutation.policy.alert.updateRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.updateRule) for documentation on this operation.

### Usage for mutation.policy.alert.updateRule:

```bash
catocli mutation policy alert updateRule -h

catocli mutation policy alert updateRule <json>

catocli mutation policy alert updateRule --json-file mutation.policy.alert.updateRule.json

catocli mutation policy alert updateRule '{"alertPolicyMutationInput":{"revision":{"id":"id"}},"alertUpdateRuleInput":{"id":"id","rule":{"advancedFilters":[[{"fieldName":"access_method","operator":"is","values":["string1","string2"]}]],"advancedPostAggFilters":[[{"aggType":"avg","filter":{"fieldName":"access_method","operator":"is","values":["string1","string2"]}}]],"aggregationConfig":{"clear":{"clearAfter":{"unit":"MONTHS","value":1},"unconditionally":true},"window":{"type":"SLIDING","windowDuration":{"unit":"MONTHS","value":1}}},"description":"string","dimensions":[{"fieldName":"access_method"}],"enabled":true,"labels":["string1","string2"],"name":"string","severity":"LOW","source":"TUNNEL","templateId":"id","tracking":{"alert":{"enabled":true,"frequency":"HOURLY","mailingList":[{"by":"ID","input":"string"}],"subscriptionGroup":[{"by":"ID","input":"string"}],"webhook":[{"by":"ID","input":"string"}]},"event":{"enabled":true}}}}}'

catocli mutation policy alert updateRule '{
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    },
    "alertUpdateRuleInput": {
        "id": "id",
        "rule": {
            "advancedFilters": [
                [
                    {
                        "fieldName": "access_method",
                        "operator": "is",
                        "values": [
                            "string1",
                            "string2"
                        ]
                    }
                ]
            ],
            "advancedPostAggFilters": [
                [
                    {
                        "aggType": "avg",
                        "filter": {
                            "fieldName": "access_method",
                            "operator": "is",
                            "values": [
                                "string1",
                                "string2"
                            ]
                        }
                    }
                ]
            ],
            "aggregationConfig": {
                "clear": {
                    "clearAfter": {
                        "unit": "MONTHS",
                        "value": 1
                    },
                    "unconditionally": true
                },
                "window": {
                    "type": "SLIDING",
                    "windowDuration": {
                        "unit": "MONTHS",
                        "value": 1
                    }
                }
            },
            "description": "string",
            "dimensions": [
                {
                    "fieldName": "access_method"
                }
            ],
            "enabled": true,
            "labels": [
                "string1",
                "string2"
            ],
            "name": "string",
            "severity": "LOW",
            "source": "TUNNEL",
            "templateId": "id",
            "tracking": {
                "alert": {
                    "enabled": true,
                    "frequency": "HOURLY",
                    "mailingList": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "subscriptionGroup": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "webhook": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ]
                },
                "event": {
                    "enabled": true
                }
            }
        }
    }
}'
```

#### Operation Arguments for mutation.policy.alert.updateRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
`alertUpdateRuleInput` [AlertUpdateRuleInput] - (required) Parameters for this policy operation.
