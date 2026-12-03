# Trends and learning

Use trends to generate ideas, not to infer reuse rights or guaranteed reach.
Use official platform APIs with authorized access or user-provided links only.
Do not scrape contrary to platform terms or invent unavailable metrics.
The user may provide links, view counts and publication times directly.

## Rank by views per hour

1. Define the topic, platform and observation window.
2. Collect eligible public links from an official API or the user.
3. Record title, creator, link and publication timestamp with time zone.
4. Record view count and the timestamp at which it was observed.
5. Compute age in hours as observation time minus publication time.
6. Divide observed views by positive age in hours.
7. Sort by this average views-per-hour value, highest first.
8. Show views, age, observation time, rate and link in the results.
9. Flag missing counts, uncertain timestamps and age zero or less.
10. Do not rank entries with missing or invalid inputs as if measured.

This is a lifetime average, not the current instantaneous growth rate.
Very new posts can have unstable rates; label them and compare similar ages.
Compare within the same platform and relevant topic where possible.
View counts may be delayed or revised by the platform.
Different audience sizes and promotion can explain apparent differences.
Exclude leaks and play-early claims from the candidate list.
A high rank never grants permission to reuse a creator's video.
Obtain explicit permission before downloading or cutting third-party material.

## CSV learning log

Create or update a log only with the user's approval.
Use one row per actual post and leave unknown fields empty.
A usable UTF-8 CSV header is:

```csv
post_id,date,time,timezone,platform,pillar,format,source,credit,hook,length_sec,test_name,views_12h,views_24h,views_72h,likes,shares,comments,saves,notes
```

Use a stable post identifier and ISO date where available.
Record the actual platform and posting time, not a planned time.
Identify the source and creator without recording private credentials.
`test_name` describes the single changed variable and variant.
Each views field is a real observation near its labeled age.
Record when other engagement metrics were observed in `notes`.
Quote CSV fields containing commas, quotes or newlines using normal CSV rules.
Do not use names or other personal data in the log.
Do not fill missing metrics with estimates, zeros or invented values.

## Daily learning

- Record actual results supplied by the user or authorized platform API.
- Compare posts with the same platform and similar age.
- Check for differing subject, audience and timing before attributing a result.
- Avoid a firm verdict before 24 hours; use 72-hour reads when available.
- Record the sample size, observation window and missing data.
- Propose one experiment, such as changing the hook wording.
- Keep the remaining variables as consistent as practical.
- Treat results as observations rather than proof of causation.

## Weekly review

1. Identify the top and bottom three posts with comparable metrics.
2. Report the number of posts and any incomplete observations.
3. Calculate median views by platform, content pillar and time slot when useful.
4. Separate groups with insufficient data rather than claiming a winner.
5. Note possible confounders such as different topics or audience sizes.
6. Summarize one observed win, one weak result and uncertainty.
7. Select a single-variable test for the coming week.
8. Record the test and revisit it after comparable observations.
9. Never promise reach, revenue or a platform recommendation.
