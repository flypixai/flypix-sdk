# MapSharing


## Fields

| Field                                                                                        | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `is_community`                                                                               | *bool*                                                                                       | :heavy_check_mark:                                                                           | Published to the community: listed publicly and viewable without signing in. Needs is_shared |
| `is_shared`                                                                                  | *bool*                                                                                       | :heavy_check_mark:                                                                           | Anyone signed in who has the map's id can view it                                            |