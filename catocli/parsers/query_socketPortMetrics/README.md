
## CATO-CLI - query.socketPortMetrics:
[Click here](https://api.catonetworks.com/documentation/#query-query.socketPortMetrics) for documentation on this operation.

### Usage for query.socketPortMetrics:

```bash
catocli query socketPortMetrics -h

catocli query socketPortMetrics <json>

catocli query socketPortMetrics --json-file query.socketPortMetrics.json

catocli query socketPortMetrics '{"from":1,"limit":1,"socketPortMetricsDimension":[{"fieldName":"account_id"}],"socketPortMetricsFilter":[[{"fieldName":"account_id","operator":"is","values":["string1","string2"]}]],"socketPortMetricsMeasure":[{"aggType":"sum","alias":"string","fieldName":"account_id","trend":true}],"socketPortMetricsPostAggFilter":[[{"aggType":"sum","filter":{"fieldName":"account_id","operator":"is","values":["string1","string2"]}}]],"socketPortMetricsSort":[{"alias":"string","fieldName":"account_id","order":"asc"}],"timeFrame":"last.P1D"}'

catocli query socketPortMetrics '{
    "from": 1,
    "limit": 1,
    "socketPortMetricsDimension": [
        {
            "fieldName": "account_id"
        }
    ],
    "socketPortMetricsFilter": [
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
    "socketPortMetricsMeasure": [
        {
            "aggType": "sum",
            "alias": "string",
            "fieldName": "account_id",
            "trend": true
        }
    ],
    "socketPortMetricsPostAggFilter": [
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
    "socketPortMetricsSort": [
        {
            "alias": "string",
            "fieldName": "account_id",
            "order": "asc"
        }
    ],
    "timeFrame": "last.P1D"
}'
```

## Advanced Usage
### Additional Examples
- 1 Day sum of traffic by site, socket_interface, device_id
- Traffic patterns by site and interface
- Traffic distribution across devices

# 1 Day sum of traffic by site, socket_interface, device_id

```bash
# 1 Day sum of traffic by site, socket_interface, device_id
catocli query socketPortMetrics '{
    "socketPortMetricsDimension": [
        {
            "fieldName": "socket_interface"
        },
        {
            "fieldName": "device_id"
        },
        {
            "fieldName": "site_id"
        },
        {
            "fieldName": "site_name"
        }
    ],
    "socketPortMetricsFilter": [],
    "socketPortMetricsMeasure": [
        {
            "aggType": "sum",
            "fieldName": "bytes_upstream"
        },
        {
            "aggType": "sum",
            "fieldName": "bytes_downstream"
        },
        {
            "aggType": "sum",
            "fieldName": "bytes_total"
        }
    ],
    "socketPortMetricsSort": [],
    "timeFrame": "last.P1D"
}'
```

# Traffic patterns by site and interface

```bash
# Traffic patterns by site and interface
catocli query socketPortMetrics '{
    "socketPortMetricsDimension": [
        {"fieldName": "socket_interface"},
        {"fieldName": "device_id"},
        {"fieldName": "site_id"},
        {"fieldName": "site_name"}
    ],
    "socketPortMetricsMeasure": [
        {"aggType": "sum", "fieldName": "bytes_upstream"},
        {"aggType": "sum", "fieldName": "bytes_downstream"},
        {"aggType": "sum", "fieldName": "bytes_total"}
    ],
    "socketPortMetricsSort": [
        {"fieldName": "bytes_total", "order": "desc"}
    ],
    "timeFrame": "last.P1D"
}' -f csv --csv-filename socketPortMetrics_traffic_by_site_interface.csv
```

# Traffic distribution across devices

```bash
# Traffic distribution across devices
catocli query socketPortMetrics '{
    "socketPortMetricsDimension": [
        {
            "fieldName": "device_id"
        },
        {
            "fieldName": "site_name"
        }
    ],
    "socketPortMetricsFilter": [],
    "socketPortMetricsMeasure": [
        {
            "aggType": "sum",
            "fieldName": "bytes_total"
        },
        {
            "aggType": "avg",
            "fieldName": "throughput_downstream"
        },
        {
            "aggType": "avg",
            "fieldName": "throughput_upstream"
        }
    ],
    "socketPortMetricsSort": [
        {
            "fieldName": "bytes_total",
            "order": "desc"
        }
    ],
    "timeFrame": "last.P1D"
}' -f csv --csv-filename socketPortMetrics_site_bw_by_device.csv
```

## Field Name Reference

### Valid values for socketPortMetricsDimension, and socketPortMetricsMeasure
Valid values: `account_id`, `bytes_downstream`, `bytes_total`, `bytes_upstream`, `cellular_rsrp`, `cellular_rsrq`, `cellular_rssi`, `cellular_signal_strength`, `cellular_sinr`, `device_id`, `ha_role`, `physical_interface_type`, `sim_num`, `site_id`, `site_name`, `socket_interface`, `socket_interface_role`, `throughput_downstream`, `throughput_upstream`, `transport_type`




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


#### Operation Arguments for query.socketPortMetrics ####

`accountID` [ID] - (required) Account ID
`from` [Int] - (required) Zero-based offset of the first record to return.
`limit` [Int] - (required) Maximum number of records to return.
`socketPortMetricsDimension` [SocketPortMetricsDimension[]] - (required) Fields used to group the result.
`socketPortMetricsFilter` [SocketPortMetricsFilter[]] - (required) Defines groups of conditions. A row matches if it meets every condition in at least one group. Note: Use instead of legacy filters field.
`socketPortMetricsMeasure` [SocketPortMetricsMeasure[]] - (required) Calculations to include in the result.
`socketPortMetricsPostAggFilter` [SocketPortMetricsPostAggFilter[]] - (required) Defines groups of post-aggregation conditions. A result row matches if it meets every condition in at least one group. Note: Use instead of legacy postAggFilters field.
`socketPortMetricsSort` [SocketPortMetricsSort[]] - (required) Sort criteria for the returned socket port metric records.
`timeFrame` [TimeFrame] - (required) Time range covered by the requested data.
