
## CATO-CLI - mutation.networkConfig.bandwidthManagement.updateSiteSettings:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.bandwidthManagement.updateSiteSettings) for documentation on this operation.

### Usage for mutation.networkConfig.bandwidthManagement.updateSiteSettings:

```bash
catocli mutation networkConfig bandwidthManagement updateSiteSettings -h

catocli mutation networkConfig bandwidthManagement updateSiteSettings <json>

catocli mutation networkConfig bandwidthManagement updateSiteSettings --json-file mutation.networkConfig.bandwidthManagement.updateSiteSettings.json

catocli mutation networkConfig bandwidthManagement updateSiteSettings '{"networkConfigBandwidthManagementUpdateSiteSettingsInput":{"siteSetting":[{"allWanOverrides":[{"download":{"scale":"ABSOLUTE","value":1},"dscpRemarking":1,"dscpRemarkingOuterHeader":true,"limitType":"NO_LIMIT","priority":{"by":"ID","input":"string"},"upload":{"scale":"ABSOLUTE","value":1}}],"interfaceOverrides":[{"interfaceId":"id","overrides":[{"download":{"scale":"ABSOLUTE","value":1},"dscpRemarking":1,"dscpRemarkingOuterHeader":true,"limitType":"NO_LIMIT","priority":{"by":"ID","input":"string"},"upload":{"scale":"ABSOLUTE","value":1}}]}],"site":{"by":"ID","input":"string"},"useSingleWanQosPolicy":true}]}}'

catocli mutation networkConfig bandwidthManagement updateSiteSettings '{
    "networkConfigBandwidthManagementUpdateSiteSettingsInput": {
        "siteSetting": [
            {
                "allWanOverrides": [
                    {
                        "download": {
                            "scale": "ABSOLUTE",
                            "value": 1
                        },
                        "dscpRemarking": 1,
                        "dscpRemarkingOuterHeader": true,
                        "limitType": "NO_LIMIT",
                        "priority": {
                            "by": "ID",
                            "input": "string"
                        },
                        "upload": {
                            "scale": "ABSOLUTE",
                            "value": 1
                        }
                    }
                ],
                "interfaceOverrides": [
                    {
                        "interfaceId": "id",
                        "overrides": [
                            {
                                "download": {
                                    "scale": "ABSOLUTE",
                                    "value": 1
                                },
                                "dscpRemarking": 1,
                                "dscpRemarkingOuterHeader": true,
                                "limitType": "NO_LIMIT",
                                "priority": {
                                    "by": "ID",
                                    "input": "string"
                                },
                                "upload": {
                                    "scale": "ABSOLUTE",
                                    "value": 1
                                }
                            }
                        ]
                    }
                ],
                "site": {
                    "by": "ID",
                    "input": "string"
                },
                "useSingleWanQosPolicy": true
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.networkConfig.bandwidthManagement.updateSiteSettings ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigBandwidthManagementUpdateSiteSettingsInput` [NetworkConfigBandwidthManagementUpdateSiteSettingsInput] - (required) N/A
