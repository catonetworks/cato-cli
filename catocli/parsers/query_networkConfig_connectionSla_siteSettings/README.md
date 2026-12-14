
## CATO-CLI - query.networkConfig.connectionSla.siteSettings:
[Click here](https://api.catonetworks.com/documentation/#query-query.networkConfig.connectionSla.siteSettings) for documentation on this operation.

### Usage for query.networkConfig.connectionSla.siteSettings:

```bash
catocli query networkConfig connectionSla siteSettings -h

catocli query networkConfig connectionSla siteSettings <json>

catocli query networkConfig connectionSla siteSettings --json-file query.networkConfig.connectionSla.siteSettings.json

catocli query networkConfig connectionSla siteSettings '{"networkConfigConnectionSlaSiteSettingsInput":{"site":{"by":"ID","input":"string"}}}'

catocli query networkConfig connectionSla siteSettings '{
    "networkConfigConnectionSlaSiteSettingsInput": {
        "site": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for query.networkConfig.connectionSla.siteSettings ####

`accountId` [ID] - (required) ID of the account whose network configuration is requested.
`networkConfigConnectionSlaSiteSettingsInput` [NetworkConfigConnectionSlaSiteSettingsInput] - (required) N/A
