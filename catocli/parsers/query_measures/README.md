
## CATO-CLI - query.measures:
[Click here](https://api.catonetworks.com/documentation/#query-query.measures) for documentation on this operation.

### Usage for query.measures:

```bash
catocli query measures -h

catocli query measures <json>

catocli query measures --json-file query.measures.json

catocli query measures '{"contextTypes":["CLIENT_STATS"],"from":1,"limit":1,"measuresDimension":[{"fieldName":"account_id"}],"measuresFilter":[[{"fieldName":"account_id","operator":"is","values":["string1","string2"]}]],"measuresMeasure":[{"aggType":"sum","alias":"string","fieldName":"account_id","trend":true}],"measuresPostAggFilter":[[{"aggType":"sum","filter":{"fieldName":"account_id","operator":"is","values":["string1","string2"]}}]],"measuresSort":[{"alias":"string","fieldName":"account_id","order":"asc"}],"timeFrame":"last.P1D"}'

catocli query measures '{
    "contextTypes": [
        "CLIENT_STATS"
    ],
    "from": 1,
    "limit": 1,
    "measuresDimension": [
        {
            "fieldName": "account_id"
        }
    ],
    "measuresFilter": [
        [
            {
                "fieldName": "account_id",
                "operator": "is",
                "values": [
                    "string1",
                    "string2"
                ]
            }
        ]
    ],
    "measuresMeasure": [
        {
            "aggType": "sum",
            "alias": "string",
            "fieldName": "account_id",
            "trend": true
        }
    ],
    "measuresPostAggFilter": [
        [
            {
                "aggType": "sum",
                "filter": {
                    "fieldName": "account_id",
                    "operator": "is",
                    "values": [
                        "string1",
                        "string2"
                    ]
                }
            }
        ]
    ],
    "measuresSort": [
        {
            "alias": "string",
            "fieldName": "account_id",
            "order": "asc"
        }
    ],
    "timeFrame": "last.P1D"
}'
```


#### TimeFrame Parameter Examples

The `timeFrame` parameter supports both relative time ranges and absolute date ranges:

**Relative Time Ranges:**
- "last.PT5M" = Previous 5 minutes
- "last.PT1H" = Previous 1 hour  
- "last.P1D" = Previous 1 day
- "last.P14D" = Previous 14 days
- "last.P1M" = Previous 1 month

**Absolute Date Ranges:**
Format: `"utc.YYYY-MM-{DD/HH:MM:SS--DD/HH:MM:SS}"`

- Single day: "utc.2023-02-{28/00:00:00--28/23:59:59}"  
- Multiple days: "utc.2023-02-{25/00:00:00--28/23:59:59}"  
- Specific hours: "utc.2023-02-{28/09:00:00--28/17:00:00}"
- Across months: "utc.2023-{01-28/00:00:00--02-03/23:59:59}"


#### Operation Arguments for query.measures ####

`accountID` [ID] - (required) Account ID
`contextTypes` [MeasuresContextType[]] - (required) Context type to query. Exactly one is accepted. Default Value: ['CLIENT_STATS', 'DEVICE_POSTURE_VISIBILITY', 'LICENSE_METRICS', 'SITE_QOS_DATA', 'SOCKET_STATS', 'SOCKET_WIFI', 'TRACEROUTE', 'UCAAS']
`from` [Int] - (required) Zero-based offset of the first record to return.
`limit` [Int] - (required) Maximum number of records to return.
`measuresDimension` [MeasuresDimension[]] - (required) Fields used to group the result.
`measuresFilter` [MeasuresFilter[]] - (required) Defines groups of conditions. A row matches if it meets every condition in at least one group. Note: Use instead of legacy filters field.
`measuresMeasure` [MeasuresMeasure[]] - (required) Calculations to include in the result.
`measuresPostAggFilter` [MeasuresPostAggFilter[]] - (required) Defines groups of post-aggregation conditions. A result row matches if it meets every condition in at least one group. Note: Use instead of legacy postAggFilters field.
`measuresSort` [MeasuresSort[]] - (required) Sort criteria for the returned Measures records.
`timeFrame` [TimeFrame] - (required) Time range covered by the requested data.
