
## CATO-CLI - mutation.licensing.updateCommercialLicense:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.updateCommercialLicense) for documentation on this operation.

### Usage for mutation.licensing.updateCommercialLicense:

```bash
catocli mutation licensing updateCommercialLicense -h

catocli mutation licensing updateCommercialLicense <json>

catocli mutation licensing updateCommercialLicense --json-file mutation.licensing.updateCommercialLicense.json

catocli mutation licensing updateCommercialLicense '{"updateCommercialLicenseInput":{"licenseId":"id","startDate":"2026-01-02T15:04:05Z"}}'

catocli mutation licensing updateCommercialLicense '{
    "updateCommercialLicenseInput": {
        "licenseId": "id",
        "startDate": "2026-01-02T15:04:05Z"
    }
}'
```

#### Operation Arguments for mutation.licensing.updateCommercialLicense ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`updateCommercialLicenseInput` [UpdateCommercialLicenseInput] - (required) Input for the update-commercial-license operation.
