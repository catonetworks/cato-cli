
## CATO-CLI - mutation.xdr.deleteStoryComment:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.xdr.deleteStoryComment) for documentation on this operation.

### Usage for mutation.xdr.deleteStoryComment:

```bash
catocli mutation xdr deleteStoryComment -h

catocli mutation xdr deleteStoryComment <json>

catocli mutation xdr deleteStoryComment --json-file mutation.xdr.deleteStoryComment.json

catocli mutation xdr deleteStoryComment '{"deleteStoryCommentInput":{"commentId":"id","storyId":"id"}}'

catocli mutation xdr deleteStoryComment '{
    "deleteStoryCommentInput": {
        "commentId": "id",
        "storyId": "id"
    }
}'
```

#### Operation Arguments for mutation.xdr.deleteStoryComment ####

`accountId` [ID] - (required) ID of the account whose stories to update.
`deleteStoryCommentInput` [DeleteStoryCommentInput] - (required) The story ID and ID of the comment to delete.
