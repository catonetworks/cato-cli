
## CATO-CLI - query.events:
[Click here](https://api.catonetworks.com/documentation/#query-query.events) for documentation on this operation.

### Usage for query.events:

```bash
catocli query events -h

catocli query events <json>

catocli query events --json-file query.events.json

catocli query events '{"eventsDimension":[{"fieldName":"access_method"}],"eventsFilter":[[{"fieldName":"access_method","operator":"is","values":["string1","string2"]}]],"eventsMeasure":[{"aggType":"sum","alias":"string","fieldName":"access_method","trend":true}],"eventsPostAggFilter":[[{"aggType":"sum","filter":{"fieldName":"access_method","operator":"is","values":["string1","string2"]}}]],"eventsSort":[{"alias":"string","fieldName":"access_method","order":"asc"}],"from":1,"includeEmptyDimension":true,"limit":1,"timeFrame":"last.P1D"}'

catocli query events '{
    "eventsDimension": [
        {
            "fieldName": "access_method"
        }
    ],
    "eventsFilter": [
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
    "eventsMeasure": [
        {
            "aggType": "sum",
            "alias": "string",
            "fieldName": "access_method",
            "trend": true
        }
    ],
    "eventsPostAggFilter": [
        [
            {
                "aggType": "sum",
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
    "eventsSort": [
        {
            "alias": "string",
            "fieldName": "access_method",
            "order": "asc"
        }
    ],
    "from": 1,
    "includeEmptyDimension": true,
    "limit": 1,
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


#### Operation Arguments for query.events ####

`accountID` [ID] - (required) Account ID
`eventsDimension` [EventsDimension[]] - (required) Fields used to group the result.
`eventsFilter` [EventsFilter[]] - (required) Defines groups of conditions. A row matches if it meets every condition in at least one group. Note: Use instead of legacy filters field.
`eventsMeasure` [EventsMeasure[]] - (required) Calculations to include in the result.
`eventsPostAggFilter` [EventsPostAggFilter[]] - (required) Defines groups of post-aggregation conditions. A result row matches if it meets every condition in at least one group. Note: Use instead of legacy postAggFilters field.
`eventsSort` [EventsSort[]] - (required) Sort criteria for the returned event records.
`from` [Int] - (required) Zero-based offset of the first record to return.
`includeEmptyDimension` [Boolean] - (required) When true, rows with empty/null values for a grouped dimension (e.g., country, device type) are returned as an empty group rather than excluded. This ensures consistent totals in API queries and surfaces previously hidden data in CMA dashboards and reports. Defaults to false.
`limit` [Int] - (required) Maximum number of records to return.
`timeFrame` [TimeFrame] - (required) Time range covered by the requested data.
