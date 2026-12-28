
## CATO-CLI - query.networkConfig.bandwidthManagement.siteSettings:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.bandwidthManagement.siteSettings) for documentation on this operation.

### Usage for query.networkConfig.bandwidthManagement.siteSettings:

```bash
catocli query networkConfig bandwidthManagement siteSettings -h

catocli query networkConfig bandwidthManagement siteSettings <json>

catocli query networkConfig bandwidthManagement siteSettings --json-file query.networkConfig.bandwidthManagement.siteSettings.json

catocli query networkConfig bandwidthManagement siteSettings '{"networkConfigBandwidthManagementSiteSettingsInput":{"id":"id","site":{"by":"ID","input":"string"}}}'

catocli query networkConfig bandwidthManagement siteSettings '{
    "networkConfigBandwidthManagementSiteSettingsInput": {
        "id": "id",
        "site": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.bandwidthManagement.siteSettings ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigBandwidthManagementSiteSettingsInput` [NetworkConfigBandwidthManagementSiteSettingsInput] - (required) N/A
