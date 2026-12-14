
## CATO-CLI - mutation.networkConfig.connectionSla.updateSiteSettings:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.connectionSla.updateSiteSettings) for documentation on this operation.

### Usage for mutation.networkConfig.connectionSla.updateSiteSettings:

```bash
catocli mutation networkConfig connectionSla updateSiteSettings -h

catocli mutation networkConfig connectionSla updateSiteSettings <json>

catocli mutation networkConfig connectionSla updateSiteSettings --json-file mutation.networkConfig.connectionSla.updateSiteSettings.json

catocli mutation networkConfig connectionSla updateSiteSettings '{"networkConfigConnectionSlaUpdateSiteSettingsInput":{"siteSettings":[{"activeActiveThresholds":{"excludeLink":true,"exclusionDurationSeconds":1,"jitterMs":1,"latencyMs":1,"mode":"SMART","overrideAccount":true,"packetLossPercent":1},"activePassiveThresholds":{"averageLatencyMs":1,"averageLatencyTimeWindowPercent":1,"evaluationPeriodSeconds":1,"mode":"SMART","overrideAccount":true,"packetLossPercent":1,"packetLossTimeWindowPercent":1},"keepalive":{"lastResortIntervalSeconds":1,"overrideAccount":true,"primaryIntervalSeconds":1,"secondaryIntervalSeconds":1},"lastResortLink":{"activateAfterSeconds":1,"overrideAccount":true},"reconnectToPreferredPop":{"enabled":true,"intervalMinutes":1,"overrideAccount":true},"site":{"by":"ID","input":"string"}}]}}'

catocli mutation networkConfig connectionSla updateSiteSettings '{
    "networkConfigConnectionSlaUpdateSiteSettingsInput": {
        "siteSettings": [
            {
                "activeActiveThresholds": {
                    "excludeLink": true,
                    "exclusionDurationSeconds": 1,
                    "jitterMs": 1,
                    "latencyMs": 1,
                    "mode": "SMART",
                    "overrideAccount": true,
                    "packetLossPercent": 1
                },
                "activePassiveThresholds": {
                    "averageLatencyMs": 1,
                    "averageLatencyTimeWindowPercent": 1,
                    "evaluationPeriodSeconds": 1,
                    "mode": "SMART",
                    "overrideAccount": true,
                    "packetLossPercent": 1,
                    "packetLossTimeWindowPercent": 1
                },
                "keepalive": {
                    "lastResortIntervalSeconds": 1,
                    "overrideAccount": true,
                    "primaryIntervalSeconds": 1,
                    "secondaryIntervalSeconds": 1
                },
                "lastResortLink": {
                    "activateAfterSeconds": 1,
                    "overrideAccount": true
                },
                "reconnectToPreferredPop": {
                    "enabled": true,
                    "intervalMinutes": 1,
                    "overrideAccount": true
                },
                "site": {
                    "by": "ID",
                    "input": "string"
                }
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.connectionSla.updateSiteSettings ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigConnectionSlaUpdateSiteSettingsInput` [NetworkConfigConnectionSlaUpdateSiteSettingsInput] - (required) N/A
