
## CATO-CLI - query.measuresTimeSeries:
[Click here](https://api.catonetworks.com/documentation/#query-query.measuresTimeSeries) for documentation on this operation.

### Usage for query.measuresTimeSeries:

```bash
catocli query measuresTimeSeries -h

catocli query measuresTimeSeries <json>

catocli query measuresTimeSeries --json-file query.measuresTimeSeries.json

catocli query measuresTimeSeries '{"buckets":1,"contextTypes":["CLIENT_STATS"],"cursor":"string","measuresDimension":[{"fieldName":"account_id"}],"measuresFilter":[[{"fieldName":"account_id","operator":"is","values":["string1","string2"]}]],"measuresMeasure":[{"aggType":"sum","alias":"string","fieldName":"account_id","trend":true}],"paginated":true,"perSecond":true,"timeFrame":"last.P1D","useDefaultSizeBucket":true,"withMissingData":true}'

catocli query measuresTimeSeries '{
    "buckets": 1,
    "contextTypes": [
        "CLIENT_STATS"
    ],
    "cursor": "string",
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
    "paginated": true,
    "perSecond": true,
    "timeFrame": "last.P1D",
    "useDefaultSizeBucket": true,
    "withMissingData": true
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


#### Operation Arguments for query.measuresTimeSeries ####

`accountID` [ID] - (required) Account ID
`buckets` [Int] - (required) Number of time buckets to return.
`contextTypes` [MeasuresContextType[]] - (required) Context type to query. Exactly one is accepted. Default Value: ['CLIENT_STATS', 'DEVICE_POSTURE_VISIBILITY', 'LICENSE_METRICS', 'SITE_QOS_DATA', 'SOCKET_STATS', 'SOCKET_WIFI', 'TRACEROUTE', 'UCAAS']
`cursor` [String] - (required) nextCursor of the previous page, sent with the same arguments; omit it for the first page.
`measuresDimension` [MeasuresDimension[]] - (required) Fields used to group the result.
`measuresFilter` [MeasuresFilter[]] - (required) Defines groups of conditions. A row matches if it meets every condition in at least one group. Note: Use instead of legacy filters field.
`measuresMeasure` [MeasuresMeasure[]] - (required) Calculations to include in the result.
`paginated` [Boolean] - (required) Returns the result in pages, keeping all the buckets of each dimension value on the same page.
`perSecond` [Boolean] - (required) whether to normalize the data into per second (i.e. divide by granularity)
`timeFrame` [TimeFrame] - (required) Time range covered by the requested data.
`useDefaultSizeBucket` [Boolean] - (required) In case we want to have the default size bucket (from properties)
`withMissingData` [Boolean] - (required) If false, the data field will be set to '0' for buckets with no reported data. Otherwise it will be set to -1
