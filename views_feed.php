<?php
// views_feed.php — generate the combined all-time pageview JSON for the blog.
//
// Runs INSIDE the matomo container (docker exec matomo php /tmp/views_feed.php)
// and queries the Matomo MariaDB directly, because this instance's public API
// plugin is not usable (every module=api call 404s with "The plugin api was
// not found"). DB credentials come from environment variables passed by
// refresh_views.sh (sourced from matomo-src/.env on the host) — so nothing
// secret is committed to this public repo.
//
// THIS IS THE SINGLE SOURCE OF TRUTH for the blog pageview counter. Both
// fronts read the same JSON it emits, so a single post shows ONE number that
// grows no matter which domain the reader used:
//
//   * terrygzhou.github.io (this Jekyll mirror, site 2) — same-origin fetch of
//     assets/views-data.json, refreshed hourly by refresh_views.sh (git push
//     to GitHub Pages).
//   * eywalink.org (the Astro/Cloudflare main site, site 1) — cross-origin
//     fetch of the very same file (GitHub Pages serves access-control-allow-
//     origin: *), with its own baked copy as an offline fallback.
//
// Counts
// ──────
// Pageviews (raw `log_link_visit_action` type=1 rows referenced via
// `idaction_url`), summed across BOTH idsite=1 (eywalink.org) and idsite=2
// (terrygzhou.github.io), keyed by POST SLUG. No offsets/boosts — the number
// is the real combined pageview total. (The old version read site 2 only,
// counted distinct visits, and layered on views_offsets.json boosts — that
// inflated "56" is gone.)
//
// One-time Umami backfill (EYW-523 cutover, 2026-10-20):
//   The Umami pipeline was retired at commit 0bd2f4d without migrating its
//   cumulative pre-Matomo pageview counts. views_offsets.json holds the
//   one-time gap per slug (max(0, umami_at_cutover − matomo_now)). It is
//   applied after the Matomo query so both fronts display the true all-time
//   total. As Matomo's raw counts grow past the Umami archive value, each
//   offset decays to 0 on its own — no further action required.
//
// Matomo retention-purge gap (rebuild 2026-12-06):
//   Matomo's built-in "delete old data" (option delete_logs_enable, 30-day
//   retention) ran weekly on 2026-11-10/17/24 and 2026-12-01 (Tue 00:00 UTC)
//   and purged raw tracking rows older than 30 days, so the all-time counter
//   silently lost every pre-purge view (raw floor became 2026-11-01). The
//   purge was disabled on 2026-12-06 and re-enabled the same day with
//   delete_logs_older_than=1830 (5+ years): the raw floor (2026-11-01) sits
//   ~4.5 years inside that window, so these offsets stay valid for years.
//   views_offsets.json was
//   rebuilt as: umami_gap + max(0, last_good_snapshot − raw_current), where
//   the snapshot is the 2026-11-09 views-data.json (git 2ee5f3b, total 924)
//   — the last state before the first purge. If retention purging is ever
//   re-enabled, recompute the offsets the same way against a fresh
//   last-good snapshot before the next purge runs. If the retention window
//   is ever shortened below the raw data's age, recompute the offsets.
//
// Slug resolution (rename-proof, matches on the stable URL path):
//   site 1 eywalink  →  eywalink.org[/en|/zh]/blog/<slug>/
//   site 2 mirror    →  terrygzhou.github.io/YYYY/MM/DD/<slug>.html
// Both reduce to the same last-segment slug, so a post cross-posted to both
// domains lands under one key.
//
// Output (stdout): {
//   "site": "terrygzhou.github.io",
//   "generated_at": "...",
//   "views": { "<slug>": <combined-pageview count> }
// }
// The page's [data-views-count] elements carry data-slug="<slug>"; the JS
// looks the key up in "views".

$user = getenv('MATOMO_DB_USER') ?: 'matomo';
$pass = getenv('MATOMO_DB_PASSWORD');
$db   = getenv('MATOMO_DB_NAME') ?: 'matomo';
$host = getenv('MATOMO_DB_HOST') ?: 'mariadb'; // docker service name

if ($pass === null || $pass === '') {
    fwrite(STDERR, "MATOMO_DB_PASSWORD not set\n");
    exit(1);
}

try {
    $pdo = new PDO("mysql:host={$host};dbname={$db};charset=utf8mb4", $user, $pass);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (Exception $e) {
    fwrite(STDERR, "db connect failed: {$e->getMessage()}\n");
    exit(1);
}

// Combined all-time pageviews per slug across both sites (site 1 + site 2).
//
// Site 1 (eywalink.org) — blog pages: eywalink.org/blog/<slug> (plus optional
// /en/ /zh/ locale prefixes). Slug = last path segment after /blog/, minus an
// optional trailing slash. The bare index (/blog/) yields an empty slug and
// is dropped below (per-post counters only).
//
// Site 2 (mirror) — dated post paths. Since the EYW-523 cutover the blog
// serves EXTENSIONLESS clean URLs terrygzhou.github.io/YYYY-MM-DD/<slug>
// (2-segment /:date/:slug, no .html); the .html generation
// terrygzhou.github.io/YYYY-MM-DD/<slug>.html is matched too, and legacy
// 4-segment terrygzhou.github.io/YYYY/MM/DD/<slug>.html URLs still count, so
// pre-cutover history is preserved. Slug = last path segment with any .html
// stripped, so both URL generations key to the same slug. The extensionless
// 2-seg shape is matched with a REGEXP (anchored, exactly two path segments,
// non-empty) which deliberately excludes non-post segments such as /tags/,
// /posts/, /search/ and the host-less index.
//
// We match each site's URL shape with LIKE (no regex → no backslash escaping
// pain) and sum pageviews per slug, then merge the two per-slug maps.
$sql = "
WITH s1 AS (
    SELECT TRIM(TRAILING '/' FROM SUBSTRING_INDEX(a.name, '/blog/', -1)) AS slug,
           COUNT(*) AS views
    FROM log_link_visit_action l
    JOIN log_action a ON a.idaction = l.idaction_url
    WHERE l.idsite = 1 AND a.type = 1 AND l.idaction_url > 0
      AND (
            a.name LIKE 'eywalink.org/blog/%'
         OR a.name LIKE 'eywalink.org/en/blog/%'
         OR a.name LIKE 'eywalink.org/zh/blog/%'
      )
    GROUP BY 1
),
s2 AS (
    SELECT REPLACE(SUBSTRING_INDEX(a.name, '/', -1), '.html', '') AS slug,
           COUNT(*) AS views
    FROM log_link_visit_action l
    JOIN log_action a ON a.idaction = l.idaction_url
    WHERE l.idsite = 2 AND a.type = 1 AND l.idaction_url > 0
      AND (
        a.name LIKE 'terrygzhou.github.io/%/%/%/%.html'      -- legacy 4-seg .html (pre-cutover)
     OR a.name LIKE 'terrygzhou.github.io/%/%.html'           -- 2-seg .html /:date/:title.html
     OR a.name REGEXP '^terrygzhou\\.github\\.io/[^/]+/[^/]+$'  -- 2-seg extensionless /:date/:slug
      )
    GROUP BY 1
)
SELECT COALESCE(s1.slug, s2.slug) AS slug,
       IFNULL(s1.views, 0) + IFNULL(s2.views, 0) AS views
FROM s1 LEFT JOIN s2 ON s1.slug = s2.slug
UNION
SELECT COALESCE(s1.slug, s2.slug),
       IFNULL(s1.views, 0) + IFNULL(s2.views, 0)
FROM s2 LEFT JOIN s1 ON s1.slug = s2.slug
WHERE s1.slug IS NULL
ORDER BY views DESC";

$views = [];
foreach ($pdo->query($sql) as $row) {
    $slug = trim($row['slug']);
    if ($slug === '') {
        continue; // blog index / any host-less page — not a post
    }
    $views[$slug] = ($views[$slug] ?? 0) + (int)$row['views'];
}

// Apply the one-time Umami backfill offsets (EYW-523 cutover, 2026-10-20).
// views_offsets.json lives alongside this script; it holds the pre-Matomo
// cumulative gap per slug. As Matomo's raw counts grow past the archived
// Umami total, each offset decays to 0 on its own.
$offsetsFile = __DIR__ . '/views_offsets.json';
if (is_file($offsetsFile)) {
    $offsets = json_decode(file_get_contents($offsetsFile), true);
    if (is_array($offsets)) {
        foreach ($offsets as $slug => $offset) {
            $offset = (int)$offset;
            if ($offset <= 0) {
                continue;
            }
            $views[$slug] = ($views[$slug] ?? 0) + $offset;
        }
    }
}

// Drop slugs whose combined count is zero (the offset may have added a key
// that had no Matomo traffic; keep only slugs with a real total > 0).
$views = array_filter($views, fn($v) => $v > 0);
ksort($views);

$out = [
    'site'         => 'terrygzhou.github.io',
    'generated_at' => gmdate('c'),
    'views'        => $views,
];

echo json_encode($out, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES), "\n";
