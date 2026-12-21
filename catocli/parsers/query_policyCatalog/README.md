
## CATO-CLI - query.policyCatalog:
[Click here](https://api.catonetworks.com/documentation/#query-query.policyCatalog) for documentation on this operation.

### Usage for query.policyCatalog:

```bash
catocli query policyCatalog -h

catocli query policyCatalog <json>

catocli query policyCatalog --json-file query.policyCatalog.json

catocli query policyCatalog '{"id":"id","policyCatalogGroupListInput":{"filter":{"type":"DOMAIN"},"paging":{"from":1,"limit":1},"sort":{"useCaseCount":{"direction":"ASC","priority":1}}},"policyCatalogUseCaseListInput":{"filter":{"compliance":[{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]}],"criticality":[{"eq":"string","in":["string1","string2"],"neq":"string","nin":["string1","string2"]}],"domain":[{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]}],"id":[{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]}],"title":[{"eq":"string","in":["string1","string2"],"neq":"string","nin":["string1","string2"]}]},"paging":{"from":1,"limit":1},"sort":{"id":{"direction":"ASC","priority":1},"title":{"direction":"ASC","priority":1}}}}'

catocli query policyCatalog '{
    "id": "id",
    "policyCatalogGroupListInput": {
        "filter": {
            "type": "DOMAIN"
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "useCaseCount": {
                "direction": "ASC",
                "priority": 1
            }
        }
    },
    "policyCatalogUseCaseListInput": {
        "filter": {
            "compliance": [
                {
                    "eq": "id",
                    "in": [
                        "id1",
                        "id2"
                    ],
                    "neq": "id",
                    "nin": [
                        "id1",
                        "id2"
                    ]
                }
            ],
            "criticality": [
                {
                    "eq": "string",
                    "in": [
                        "string1",
                        "string2"
                    ],
                    "neq": "string",
                    "nin": [
                        "string1",
                        "string2"
                    ]
                }
            ],
            "domain": [
                {
                    "eq": "id",
                    "in": [
                        "id1",
                        "id2"
                    ],
                    "neq": "id",
                    "nin": [
                        "id1",
                        "id2"
                    ]
                }
            ],
            "id": [
                {
                    "eq": "id",
                    "in": [
                        "id1",
                        "id2"
                    ],
                    "neq": "id",
                    "nin": [
                        "id1",
                        "id2"
                    ]
                }
            ],
            "title": [
                {
                    "eq": "string",
                    "in": [
                        "string1",
                        "string2"
                    ],
                    "neq": "string",
                    "nin": [
                        "string1",
                        "string2"
                    ]
                }
            ]
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "id": {
                "direction": "ASC",
                "priority": 1
            },
            "title": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.policyCatalog ####

`accountId` [ID] - (required) N/A
`id` [ID] - (required) N/A
`policyCatalogGroupListInput` [PolicyCatalogGroupListInput] - (required) N/A
`policyCatalogUseCaseListInput` [PolicyCatalogUseCaseListInput] - (required) N/A
