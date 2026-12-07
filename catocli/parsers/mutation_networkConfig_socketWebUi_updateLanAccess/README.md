
## CATO-CLI - mutation.networkConfig.socketWebUi.updateLanAccess:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.socketWebUi.updateLanAccess) for documentation on this operation.

### Usage for mutation.networkConfig.socketWebUi.updateLanAccess:

```bash
catocli mutation networkConfig socketWebUi updateLanAccess -h

catocli mutation networkConfig socketWebUi updateLanAccess <json>

catocli mutation networkConfig socketWebUi updateLanAccess --json-file mutation.networkConfig.socketWebUi.updateLanAccess.json

catocli mutation networkConfig socketWebUi updateLanAccess '{"networkConfigSocketWebUiLanAccessSiteOverrideListInput":{"filter":{"blockAccess":{"eq":true,"neq":true},"site":[{"by":"ID","input":"string"}]},"paging":{"from":1,"limit":1},"sort":{"siteName":{"direction":"ASC","priority":1}}},"networkConfigSocketWebUiUpdateLanAccessInput":{"blockAccess":true,"siteOverrides":{"add":[{"allowedSources":{"cidr":[{"description":"string","value":"192.0.2.0/24"}],"ip":[{"description":"string","value":"192.0.2.1"}],"ipRange":[{"description":"string","value":{"from":"192.0.2.1","to":"192.0.2.1"}}]},"blockAccess":true,"site":{"by":"ID","input":"string"}}],"remove":[{"by":"ID","input":"string"}],"set":[{"allowedSources":{"cidr":[{"description":"string","value":"192.0.2.0/24"}],"ip":[{"description":"string","value":"192.0.2.1"}],"ipRange":[{"description":"string","value":{"from":"192.0.2.1","to":"192.0.2.1"}}]},"blockAccess":true,"site":{"by":"ID","input":"string"}}],"update":[{"allowedSources":{"cidr":[{"description":"string","value":"192.0.2.0/24"}],"ip":[{"description":"string","value":"192.0.2.1"}],"ipRange":[{"description":"string","value":{"from":"192.0.2.1","to":"192.0.2.1"}}]},"blockAccess":true,"site":{"by":"ID","input":"string"}}]}}}'

catocli mutation networkConfig socketWebUi updateLanAccess '{
    "networkConfigSocketWebUiLanAccessSiteOverrideListInput": {
        "filter": {
            "blockAccess": {
                "eq": true,
                "neq": true
            },
            "site": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ]
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "siteName": {
                "direction": "ASC",
                "priority": 1
            }
        }
    },
    "networkConfigSocketWebUiUpdateLanAccessInput": {
        "blockAccess": true,
        "siteOverrides": {
            "add": [
                {
                    "allowedSources": {
                        "cidr": [
                            {
                                "description": "string",
                                "value": "192.0.2.0/24"
                            }
                        ],
                        "ip": [
                            {
                                "description": "string",
                                "value": "192.0.2.1"
                            }
                        ],
                        "ipRange": [
                            {
                                "description": "string",
                                "value": {
                                    "from": "192.0.2.1",
                                    "to": "192.0.2.1"
                                }
                            }
                        ]
                    },
                    "blockAccess": true,
                    "site": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ],
            "remove": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "set": [
                {
                    "allowedSources": {
                        "cidr": [
                            {
                                "description": "string",
                                "value": "192.0.2.0/24"
                            }
                        ],
                        "ip": [
                            {
                                "description": "string",
                                "value": "192.0.2.1"
                            }
                        ],
                        "ipRange": [
                            {
                                "description": "string",
                                "value": {
                                    "from": "192.0.2.1",
                                    "to": "192.0.2.1"
                                }
                            }
                        ]
                    },
                    "blockAccess": true,
                    "site": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ],
            "update": [
                {
                    "allowedSources": {
                        "cidr": [
                            {
                                "description": "string",
                                "value": "192.0.2.0/24"
                            }
                        ],
                        "ip": [
                            {
                                "description": "string",
                                "value": "192.0.2.1"
                            }
                        ],
                        "ipRange": [
                            {
                                "description": "string",
                                "value": {
                                    "from": "192.0.2.1",
                                    "to": "192.0.2.1"
                                }
                            }
                        ]
                    },
                    "blockAccess": true,
                    "site": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ]
        }
    }
}'
```

#### Operation Arguments for mutation.networkConfig.socketWebUi.updateLanAccess ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigSocketWebUiLanAccessSiteOverrideListInput` [NetworkConfigSocketWebUiLanAccessSiteOverrideListInput] - (optional) N/A
`networkConfigSocketWebUiUpdateLanAccessInput` [NetworkConfigSocketWebUiUpdateLanAccessInput] - (required) N/A
