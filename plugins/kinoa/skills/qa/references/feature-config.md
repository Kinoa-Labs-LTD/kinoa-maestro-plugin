# QA - feature configuration

## How the app gets it

The app gets a configuration only when it asks for it (opening the feature, starting the app). A change in Kinoa or
in the user's segment does not reach the app until the next request - so after any change the operator reopens the
feature or restarts the app before a check.

Several configurations of one setting can be live; the app gets the one whose targeting the user matches (by
priority). A user outside every audience gets the setting's **default configuration**, or empty data only when the
setting has no default. A configuration's test player gets that configuration whatever its targeting says.

## Test type and plan

Read the configuration (`kinoa_feature_config_list` with `config_id`, `response_format: "detailed"`): rows, their
filters (user fields), segments, test players, status. Prepare a test user for each row (which field values match
it) and add the test user as a test player (`kinoa_feature_config_test_player`, a test action in the plan).

## Checks

| Check | How |
|---|---|
| each row | the configuration JSON for the user (`kinoa_feature_config_check_player`): the values match the expected row, every schema field is there, every type is right |
| the app uses the values | the operator opens the feature and compares with Kinoa. **The JSON tool reads only row filters**: it does not apply targeting, test players, priority or the default, so only the app shows what the user really gets |
| segmentation (optional) | a user in the audience gets the configuration; a user outside gets the default configuration (or empty data when there is no default) |
| segment move (optional) | the operator opens the feature, then does a real action that moves the user to another segment (a purchase makes a non-payer a payer). Before the feature asks again the old values stay; after reopening, the new segment's values. Never check while the feature stays open |

## Which configuration (while qa-explain-feature-config is a stub)

Read the setting's configurations (status, priority, segments, default) and the user (`kinoa_user_summary` fields,
`kinoa_audience_check_user` for each audience). Say which configuration applies and why: a live one whose audience
the user matches, by priority; a configuration in review or a draft applies only to its test players; otherwise the
default. Then, if useful, the rows that match the user (`kinoa_feature_config_check_player`) - saying it reads only
row filters.

## A check did not work

| What | Where |
|---|---|
| JSON right, app wrong | first: did the app ask again after the change? Yes: App Dev |
| configuration right, JSON wrong or empty | Kinoa Dev |
| no row matches the user | configuration (rows or filters) |
