
## CATO-CLI - mutation.networkConfig.connectionSla.updateSettings:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.connectionSla.updateSettings) for documentation on this operation.

### Usage for mutation.networkConfig.connectionSla.updateSettings:

```bash
catocli mutation networkConfig connectionSla updateSettings -h

catocli mutation networkConfig connectionSla updateSettings <json>

catocli mutation networkConfig connectionSla updateSettings --json-file mutation.networkConfig.connectionSla.updateSettings.json

catocli mutation networkConfig connectionSla updateSettings '{"networkConfigConnectionSlaUpdateSettingsInput":{"activeActiveThresholds":{"excludeLink":true,"exclusionDurationSeconds":1,"jitterMs":1,"latencyMs":1,"mode":"SMART","packetLossPercent":1},"activePassiveThresholds":{"averageLatencyMs":1,"averageLatencyTimeWindowPercent":1,"evaluationPeriodSeconds":1,"mode":"SMART","packetLossPercent":1,"packetLossTimeWindowPercent":1},"keepalive":{"lastResortIntervalSeconds":1,"primaryIntervalSeconds":1,"secondaryIntervalSeconds":1},"lastResortLink":{"activateAfterSeconds":1},"reconnectToPreferredPop":{"enabled":true,"intervalMinutes":1}}}'

catocli mutation networkConfig connectionSla updateSettings '{
    "networkConfigConnectionSlaUpdateSettingsInput": {
        "activeActiveThresholds": {
            "excludeLink": true,
            "exclusionDurationSeconds": 1,
            "jitterMs": 1,
            "latencyMs": 1,
            "mode": "SMART",
            "packetLossPercent": 1
        },
        "activePassiveThresholds": {
            "averageLatencyMs": 1,
            "averageLatencyTimeWindowPercent": 1,
            "evaluationPeriodSeconds": 1,
            "mode": "SMART",
            "packetLossPercent": 1,
            "packetLossTimeWindowPercent": 1
        },
        "keepalive": {
            "lastResortIntervalSeconds": 1,
            "primaryIntervalSeconds": 1,
            "secondaryIntervalSeconds": 1
        },
        "lastResortLink": {
            "activateAfterSeconds": 1
        },
        "reconnectToPreferredPop": {
            "enabled": true,
            "intervalMinutes": 1
        }
    }
}'
```

#### Operation Arguments for mutation.networkConfig.connectionSla.updateSettings ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigConnectionSlaUpdateSettingsInput` [NetworkConfigConnectionSlaUpdateSettingsInput] - (required) N/A
