
## CATO-CLI - mutation.sites.updateSiteBwLicense:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sites.updateSiteBwLicense) for documentation on this operation.

### Usage for mutation.sites.updateSiteBwLicense:

```bash
catocli mutation sites updateSiteBwLicense -h

catocli mutation sites updateSiteBwLicense <json>

catocli mutation sites updateSiteBwLicense --json-file mutation.sites.updateSiteBwLicense.json

catocli mutation sites updateSiteBwLicense '{"updateSiteBwLicenseInput":{"bw":1,"licenseId":"id","site":{"by":"ID","input":"string"}}}'

catocli mutation sites updateSiteBwLicense '{
    "updateSiteBwLicenseInput": {
        "bw": 1,
        "licenseId": "id",
        "site": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.sites.updateSiteBwLicense ####

`accountId` [ID] - (required) N/A
`updateSiteBwLicenseInput` [UpdateSiteBwLicenseInput] - (required) Input values to update the bandwidth allocated to a site from a pooled bandwidth license.
