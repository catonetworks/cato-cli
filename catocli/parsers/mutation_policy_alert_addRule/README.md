
## CATO-CLI - mutation.policy.alert.addRule:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policy.alert.addRule) for documentation on this operation.

### Usage for mutation.policy.alert.addRule:

```bash
catocli mutation policy alert addRule -h

catocli mutation policy alert addRule <json>

catocli mutation policy alert addRule --json-file mutation.policy.alert.addRule.json

catocli mutation policy alert addRule '{"alertAddRuleInput":{"at":{"position":"AFTER_RULE","ref":"id"},"rule":{"advancedFilters":[[{"fieldName":"access_method","operator":"is","values":["string1","string2"]}]],"advancedPostAggFilters":[[{"aggType":"avg","filter":{"fieldName":"access_method","operator":"is","values":["string1","string2"]}}]],"aggregationConfig":{"clear":{"clearAfter":{"unit":"MONTHS","value":1},"unconditionally":true},"window":{"type":"SLIDING","windowDuration":{"unit":"MONTHS","value":1}}},"description":"string","dimensions":[{"fieldName":"access_method"}],"enabled":true,"labels":["string1","string2"],"name":"string","severity":"LOW","source":"TUNNEL","templateId":"id","tracking":{"alert":{"enabled":true,"frequency":"HOURLY","mailingList":[{"by":"ID","input":"string"}],"subscriptionGroup":[{"by":"ID","input":"string"}],"webhook":[{"by":"ID","input":"string"}]},"event":{"enabled":true}}}},"alertPolicyMutationInput":{"revision":{"id":"id"}}}'

catocli mutation policy alert addRule '{
    "alertAddRuleInput": {
        "at": {
            "position": "AFTER_RULE",
            "ref": "id"
        },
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
    },
    "alertPolicyMutationInput": {
        "revision": {
            "id": "id"
        }
    }
}'
```

#### Operation Arguments for mutation.policy.alert.addRule ####

`accountId` [ID] - (required) Identifier of the account whose policy configuration is changed.
`alertAddRuleInput` [AlertAddRuleInput] - (required) Parameters for this policy operation.
`alertPolicyMutationInput` [AlertPolicyMutationInput] - (required) Parameters for this policy operation.
