# Border data

`countries_*.json.gz`, `states_50m.json.gz` and `lakes_*.json.gz` are made from Natural Earth (naturalearthdata.com), which is
in the public domain: Admin 0 countries (1:110m and 1:50m), Admin 1 states and provinces (1:50m) and lakes. Outer rings only,
coordinates rounded to two or three decimals. Each entry is `{"n": [names], "r": [[lon, lat, lon, lat ...], ...]}`.
Disputed borders are as Natural Earth draws them.
