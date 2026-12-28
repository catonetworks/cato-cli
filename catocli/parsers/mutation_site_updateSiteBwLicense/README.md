
## CATO-CLI - mutation.site.updateSiteBwLicense:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.site.updateSiteBwLicense) for documentation on this operation.

### Usage for mutation.site.updateSiteBwLicense:

```bash
catocli mutation site updateSiteBwLicense -h

catocli mutation site updateSiteBwLicense <json>

catocli mutation site updateSiteBwLicense --json-file mutation.site.updateSiteBwLicense.json

catocli mutation site updateSiteBwLicense '{"updateSiteBwLicenseInput":{"bw":1,"licenseId":"id","site":{"by":"ID","input":"string"}}}'

catocli mutation site updateSiteBwLicense '{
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

#### Operation Arguments for mutation.site.updateSiteBwLicense ####

`accountId` [ID] - (required) N/A
`updateSiteBwLicenseInput` [UpdateSiteBwLicenseInput] - (required) Input values to update the bandwidth allocated to a site from a pooled bandwidth license.
